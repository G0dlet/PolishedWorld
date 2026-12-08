"""
tests/test_melee_leave.py

Leaving under attack, and being caught at a chore (Close Combat Decomposition
§9, ML-T24; SR3, HB3, CT6, ML19): whoever walks out of a room under attack
takes one free exchange from every attacker with a Combat Action, and
whoever is attacked at a chore is surprised for a round.

- **TestTheFreeExchange** -- a rabbit walks out (`move_to(..., move_type=
  "traverse")`) from under char1's attack: one real exchange, its Combat
  Action spent, its pending call untouched and its line said; two
  attackers, one with an empty pool; a teleport is free; an attacker
  under a hold or refused by the guard does not strike, and its fight
  stands.
- **TestTheLeaverFalls** -- char2 walks out from under char1 and a third
  character, PvP patched open, the exchange replaced: killed by the first,
  the second does not strike and the move is refused; senseless, refused;
  a Major Wound's clock walks (ML14); a death through a real exit is told
  nothing more; laid on the ground by the first, the same as killed, and
  told nothing more through a real exit (DR-T26b).
- **TestTheLaidDownRabbit** -- the rabbit laid on the ground by char1's
  free exchange stays (DR-T26b; `Creature.at_pre_move`).
- **TestTheSurprise** -- char2 strikes char1 at a chore: the stamp and the
  hold a round long, the slot empty, +20 on this blow; the row reads 0 at
  the round's end; a second blow writes nothing; a body attacking, an idle
  body and a collapsed body are not surprised; `opening_wait` waits for
  the hold.
- **TestTheChore** -- the chore's own line before the exchange's; a rest's
  line to the room; a Major Wound at work finds the slot already empty
  and its clock runs (what ML-T23 left).

Red before green: against `217e7d0`'s code the module does not import --
`melee.disengage` is missing. The task's own red is a walk out from under
an attack: no exchange.

    evennia test --settings settings.py tests.test_melee_leave
"""

from unittest import mock

from evennia.utils.create import create_object

from world import fatigue, melee, timed_actions, wounds
from tests.test_melee_beat import DIE, EXCHANGE, _Beat, _record, heard
from tests.test_melee_exchange import CHARACTER, D100, RIGHT_ARM, START, STRIKE, _Exchange

PVP = "world.haven.PVP_ENABLED"
LATER = 2_000_000.0     # a deadline after the patched wounds._now
CHORE_LINE = "You break off what you were doing."


def _chore(char, key="work"):
    """A chore in the slot, with a chore's line, as `work` gives it."""
    return timed_actions.start(char, key, 60, lambda *args: None,
                               label="working", interrupt_msg=CHORE_LINE)


def _accounts(char):
    """Every character counts as puppeted, for a second attacker (MLD7)."""
    return mock.patch.object(type(char), "has_account",
                             new_callable=mock.PropertyMock, return_value=True)


class TestTheFreeExchange(_Beat):
    """char1 attacks the rabbit, and the rabbit walks out."""

    def setUp(self):
        super().setUp()
        self.begin()
        self.drain(self.target)

    def leave(self, d100=(60,), move_type="traverse"):
        with mock.patch(D100, side_effect=list(d100)) as self.d100, \
                heard(self.char1) as self.seen:
            return self.target.move_to(self.room2, move_type=move_type)

    def test_a_walk_out_takes_a_free_exchange(self):
        # The task's red: no exchange before ML-T24.
        self.assertTrue(self.leave())
        self.d100.assert_called_once()
        self.assertEqual(self.target.location, self.room2)

    def test_it_spends_a_combat_action_and_moves_no_call(self):
        left = melee.actions_left(self.char1)
        self.leave()
        self.assertEqual(melee.actions_left(self.char1), left - 1)
        self.delay.assert_not_called()
        self.assertIsNotNone(melee.intent_of(self.char1))

    def test_its_line_is_said(self):
        self.leave()
        self.assertTrue(any("miss" in line for line in self.seen[self.char1]))

    def test_two_attackers_one_with_an_empty_pool(self):
        self.skill(self.char2, "unarmed", STRIKE)
        with _accounts(self.char2), mock.patch(DIE, return_value=5):
            melee.begin(self.char2, self.target)
            self.drain(self.char2)
            with mock.patch(EXCHANGE, wraps=melee.exchange) as spy:
                self.assertTrue(self.leave())
        self.assertEqual([c.args[0] for c in spy.call_args_list], [self.char1, self.char2])
        self.d100.assert_called_once()
        self.assertEqual(melee.actions_left(self.char2), 0)

    def test_a_teleport_is_free(self):
        left = melee.actions_left(self.char1)
        self.assertTrue(self.leave(d100=(), move_type="teleport"))
        self.assertEqual(melee.actions_left(self.char1), left)

    def test_a_held_attacker_does_not_strike(self):
        self.char1.ndb.melee_hold_until = START + 10
        left = melee.actions_left(self.char1)
        self.assertTrue(self.leave(d100=()))
        self.d100.assert_not_called()
        self.assertEqual(melee.actions_left(self.char1), left)
        self.assertIsNotNone(melee.intent_of(self.char1))

    def test_the_guard_refuses_and_ends_nothing(self):
        with mock.patch("world.haven.attack_refusal", return_value="Not here."):
            self.assertTrue(self.leave(d100=()))
        self.d100.assert_not_called()
        self.assertIsNotNone(melee.intent_of(self.char1))


class TestTheLaidDownRabbit(_Beat):
    """char1 attacks the rabbit; the free exchange lays it down (DR-T26b)."""

    def setUp(self):
        super().setUp()
        self.begin()

    def test_a_rabbit_the_free_exchange_lays_down_stays(self):
        # `Creature.at_pre_move` asks the same `disengage` (DR10 (4)).
        def laid(attacker, defender):
            melee.fall(self.target, quiet=True)
            return _record()
        with mock.patch(EXCHANGE, side_effect=laid):
            moved = self.target.move_to(self.room2, move_type="traverse")
        self.assertFalse(moved)
        self.assertEqual(self.target.location, self.room1)


class TestTheLeaverFalls(_Beat):
    """char2 walks out from under char1 and char3, PvP open, the exchange replaced."""

    def setUp(self):
        super().setUp()
        pvp = mock.patch(PVP, True)
        pvp.start()
        self.addCleanup(pvp.stop)
        self.char3 = create_object(CHARACTER, key="Third", location=self.room1,
                                   home=self.room1)
        self.addCleanup(lambda: self.char3.pk and self.char3.delete())
        self.set_stats(self.char3)
        accounts = _accounts(self.char1)
        accounts.start()
        self.addCleanup(accounts.stop)
        self.begin(self.char2)
        with mock.patch(DIE, return_value=5):
            melee.begin(self.char3, self.char2)

    def leave(self, *effects):
        """The walk with each exchange's effect in turn; answers moved and the calls."""
        def struck(attacker, defender):
            effects[len(calls) - 1]()
            return _record()
        calls = []
        def counted(attacker, defender):
            calls.append(attacker)
            return struck(attacker, defender)
        with mock.patch(EXCHANGE, side_effect=counted):
            moved = self.char2.move_to(self.room2, move_type="traverse")
        return moved, calls

    def killed(self):
        self.char2.move_to(self.room2, quiet=True, move_hooks=False)   # death's form

    def test_killed_by_the_first_the_second_does_not_strike(self):
        moved, calls = self.leave(self.killed, lambda: None)
        self.assertFalse(moved)
        self.assertEqual(calls, [self.char1])

    def test_a_senseless_body_does_not_go(self):
        def senseless():
            self.char2.db.wound_clocks = {"head": LATER}
            self.char2.db.wound_unconscious = {"location": "head", "until": LATER}
        moved, calls = self.leave(senseless, lambda: None)
        self.assertFalse(moved)
        self.assertEqual(self.char2.location, self.room1)
        self.assertEqual(calls, [self.char1])

    def test_laid_down_by_the_first_the_second_does_not_strike(self):
        # DR-T26b (DR10 (4)): a body the free exchange lays on the ground
        # stays, as one it kills or knocks out; at DR-T26's protocol it
        # walked out and got up in the next room.
        moved, calls = self.leave(lambda: melee.fall(self.char2, quiet=True),
                                  lambda: None)
        self.assertFalse(moved)
        self.assertEqual(self.char2.location, self.room1)
        self.assertEqual(calls, [self.char1])

    def test_laid_down_through_an_exit_is_told_nothing_more(self):
        # DR-T26b: the exchange's `FELL` has said it; no *You cannot go there.*
        exit_ = create_object("typeclasses.exits.Exit", key="out",
                              location=self.room1, destination=self.room2)
        self.addCleanup(lambda: exit_.pk and exit_.delete())
        def laid(attacker, defender):
            melee.fall(self.char2, quiet=True)
            return _record()
        with mock.patch(EXCHANGE, side_effect=laid), heard(self.char2) as seen:
            exit_.at_traverse(self.char2, self.room2)
        self.assertEqual(self.char2.location, self.room1)
        self.assertNotIn("You cannot go there.", seen[self.char2])

    def test_a_major_wounds_clock_walks(self):
        # ML14, HL8: out of the fight, not helpless.
        def bleeding():
            self.char2.db.wound_clocks = {"left_leg": LATER}
        moved, calls = self.leave(bleeding, lambda: None)
        self.assertTrue(moved)
        self.assertEqual(self.char2.location, self.room2)
        self.assertEqual(calls, [self.char1, self.char3])

    def test_a_death_through_an_exit_is_told_nothing_more(self):
        exit_ = create_object("typeclasses.exits.Exit", key="out",
                              location=self.room1, destination=self.room2)
        self.addCleanup(lambda: exit_.pk and exit_.delete())
        with mock.patch(EXCHANGE, side_effect=lambda a, d: (self.killed(), _record())[1]), \
                heard(self.char2) as seen:
            exit_.at_traverse(self.char2, self.room2)
        self.assertNotIn("You cannot go there.", seen[self.char2])


class TestTheSurprise(_Exchange):
    """char2 strikes char1, drained, so only the attack rolls."""

    def setUp(self):
        super().setUp()
        self.skill(self.char2, "unarmed", STRIKE)
        self.drain(self.char1)

    def blow(self, d100=(90,)):
        return self.strike(defender=self.char1, attacker=self.char2, d100=d100)

    def test_a_chore_is_surprised_a_round_and_broken_off(self):
        _chore(self.char1)
        record = self.blow()
        self.assertEqual(record.modifiers.attack, melee.SURPRISED_BONUS)
        self.assertEqual(self.char1.ndb.melee_surprised_until, START + melee.ROUND_SECONDS)
        self.assertEqual(self.char1.ndb.melee_hold_until, START + melee.ROUND_SECONDS)
        self.assertIsNone(timed_actions.is_busy(self.char1))

    def test_the_stamp_expires_at_the_rounds_end(self):
        _chore(self.char1)
        self.blow()
        self.now = START + melee.ROUND_SECONDS - 0.1
        self.assertEqual(melee.modifiers(self.char2, self.char1, None).attack,
                         melee.SURPRISED_BONUS)
        self.now = START + melee.ROUND_SECONDS
        self.assertEqual(melee.modifiers(self.char2, self.char1, None).attack, 0)

    def test_a_second_blow_writes_nothing(self):
        _chore(self.char1)
        self.blow()
        self.now = START + 1
        self.drain(self.char1)
        record = self.blow()
        self.assertEqual(self.char1.ndb.melee_surprised_until, START + melee.ROUND_SECONDS)
        self.assertEqual(record.modifiers.attack, melee.SURPRISED_BONUS)

    def test_a_body_attacking_is_not_surprised(self):
        rabbit = self.rabbit()
        with mock.patch(DIE, return_value=5):
            marker = melee.begin(self.char1, rabbit)
        record = self.blow()
        self.assertEqual(record.modifiers.attack, 0)
        self.assertIsNone(self.char1.ndb.melee_surprised_until)
        self.assertIs(timed_actions.is_busy(self.char1).marker, marker)

    def test_an_idle_body_is_not_surprised(self):
        record = self.blow()
        self.assertEqual(record.modifiers.attack, 0)
        self.assertIsNone(self.char1.ndb.melee_surprised_until)

    def test_a_collapsed_bodys_recovery_runs_on(self):
        self.char1.db.collapsed = True
        marker = timed_actions.start(self.char1, fatigue.COLLAPSE_KEY, 60, lambda *a: None,
                                     label="collapsed")
        with mock.patch("world.melee._weapon_damage", return_value=0), \
                mock.patch("world.melee._damage_modifier", return_value=0):
            record = self.blow(d100=())
        self.assertEqual(record.defence, melee.HELPLESS)                  # premise
        self.assertIsNone(self.char1.ndb.melee_surprised_until)
        self.assertIs(timed_actions.is_busy(self.char1).marker, marker)

    def test_it_only_defends_until_the_round_ends(self):
        _chore(self.char1)
        self.blow()
        with mock.patch(DIE, return_value=10):
            self.assertAlmostEqual(melee.opening_wait(self.char1), melee.ROUND_SECONDS)


class TestTheChore(_Exchange):
    """char1 at a chore, struck by char2."""

    def setUp(self):
        super().setUp()
        self.skill(self.char2, "unarmed", STRIKE)
        self.drain(self.char1)

    def test_the_chores_line_comes_before_the_exchanges(self):
        _chore(self.char1)
        with heard(self.char1) as seen:
            record = self.strike(defender=self.char1, attacker=self.char2, d100=(90,))
            melee._say(self.char2, self.char1, record, self.room1)
        self.assertEqual(seen[self.char1][0], CHORE_LINE)
        self.assertIn("miss", seen[self.char1][1])

    def test_a_rest_tells_the_room(self):
        self.char1.traits.fatigue.current = 50
        self.char1.start_resting()
        self.assertEqual(timed_actions.is_busy(self.char1).key, "rest")    # premise
        with heard(self.char1, self.char2) as seen:
            self.strike(defender=self.char1, attacker=self.char2, d100=(90,))
        self.assertEqual(seen[self.char1], ["You get up, interrupting your rest."])
        self.assertTrue(any("gets up" in line for line in seen[self.char2]))

    def test_a_major_wound_at_work_finds_the_slot_empty(self):
        # What ML-T23 left: the chore is broken off before the door, so the
        # clock starts on an empty slot.
        self.char1.db.hero_glancing_off = True
        _chore(self.char1)
        busy_at_the_door = []
        door = self.char1.apply_health_damage

        def spied(*args, **kwargs):
            busy_at_the_door.append(timed_actions.is_busy(self.char1))
            return door(*args, **kwargs)

        with mock.patch.object(self.char1, "apply_health_damage", side_effect=spied), \
                mock.patch("world.melee._weapon_damage", return_value=30), \
                mock.patch("world.melee._damage_modifier", return_value=0):
            record = self.strike(defender=self.char1, attacker=self.char2,
                                 d100=(10, 1, 1, 1), where=RIGHT_ARM)
        self.assertEqual(busy_at_the_door, [None])
        self.assertEqual(record.outcome["wounds"][0]["level"], wounds.MAJOR)
        self.assertTrue(wounds.out_of_the_fight(self.char1))
        self.assertIsNone(timed_actions.is_busy(self.char1))

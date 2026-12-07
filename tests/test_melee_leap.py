"""
The leap (Dangerous Rooms Decomposition §9, DR-T22; DR11 (1), DRD7 (3)):
a species that leaps opens each fight against prey that stands with one
leap -- a Combat Action, its Athletics against the target's Evade in an
opposed test, a ready shield parrying in Evade's place; won, the target
lies for 1 + 1D3 beats and Combat Actions; no damage; only a target under
twice the creature's SIZ.

- **TestTheOpening** -- the leap as the first act and a bite as the
  second; the leap spends one Combat Action; a fight a character begins
  never leaps; `creature_turn._engage` hands `begin` the species' answer.
- **TestTheTest** -- won, the target lies for 1 + 1D3; lost and a
  stalemate keep it standing; Athletics against Evade with the modifiers;
  no damage; Evade's price on the target; a target with no Combat Action
  left meets the Athletics alone.
- **TestTheShield** -- a ready shield parries in Evade's place, with the
  style's value, no Evade's price and no wear; a club is no shield.
- **TestWhoIsNotLeaptAt** -- a target of twice the SIZ, one under it, a
  target that lies at the opening (and none after it gets up), a
  helpless one: the opening is a bite, and the leap is spent. A wolf
  that lies at its opening bites too, and leaps none after it gets up
  (OQ-DR11).
- **TestOneAFight** -- a new fight leaps again; a change of target after
  the leap is not a new opening.
- **TestTheLines** -- *The wolf leaps at you.* to the two alone; won,
  *You go down under it.* to the target and `FELL` to the rest of the
  room; lost, *You keep your feet.* to the target alone.
- **TestTheLesson** -- an Evade or a shield that won teaches its skill; a
  leap won teaches nothing.

A wolf (SIZ 10, Athletics 80, a pool of 2) leaps at char2 (SIZ 12, Evade
40, a pool of 2) in room1; char1 waits in room2 unless a test brings it
in, so the wolf's choice at its second beat (DR5) keeps char2; both are
puppeted, so neither is a statue the wolf would leave. The d100s
are the wolf's Athletics, then char2's Evade or parry. The 1D3 is
`world.melee._leap_die`.

Red before green: against `202da62`'s code the module fails -- `begin`
takes no `leap`, and `melee.leap` is missing. The task's red, written
first: a wolf's first act through `creature_turn._engage`, which is a bite.

    evennia test --settings settings.py tests.test_melee_leap
"""

from unittest import mock

from evennia.prototypes.spawner import spawn

from world import creature_turn, melee, skillcheck, timed_actions
from world.melee import EVADE, NONE, PARRY, ROUND_SECONDS
from tests.test_melee_beat import DIE, EXCHANGE, _record, heard
from tests.test_melee_exchange import D100, DODGE, START
from tests.test_melee_leave import _accounts
from tests.test_melee_prone import _Prone

LEAP_DIE = "world.melee._leap_die"
CHAR_BEAT = ROUND_SECONDS / 2       # char2's pool of 2
WOLF_BEAT = ROUND_SECONDS / 2       # the wolf's pool of 2
WON = (30, 90)                      # the wolf's 30 under 80, char2's 90 over 40
LOST = (90, 20)                     # the wolf's 90 over 80, char2's 20 under 40
BOTH_FAIL = (90, 90)                # a stalemate


class _Leap(_Prone):
    """A wolf in room1 that leaps at char2; char1 in room2."""

    def setUp(self):
        super().setUp()
        patcher = _accounts(self.char1)         # both characters prey, no statue
        patcher.start()
        self.addCleanup(patcher.stop)
        self.char1.location = self.room2
        self.wolf = spawn("wolf")[0]
        self.addCleanup(lambda: self.wolf.pk and self.wolf.delete())
        self.wolf.location = self.room1

    def fight(self, target=None, leap=True):
        """The wolf's fight begun, the Initiative's die at 5; its marker."""
        with mock.patch(DIE, return_value=5):
            marker = melee.begin(self.wolf, target or self.char2, leap=leap)
        self.assertIsNotNone(marker)                            # premise
        return marker

    def act(self, marker, d100=(), die=2):
        """
        One wolf beat with the exchange replaced and the dice fixed; the
        leap's record is kept from `melee.leap`, which still runs.
        """
        self.records = []
        real = getattr(melee, "leap", None)     # None before DR-T22: the red reads the bite

        def keep(*args):
            record = real(*args)
            self.records.append(record)
            return record

        with mock.patch(EXCHANGE, return_value=_record()) as self.exchange, \
                mock.patch("world.melee.leap", side_effect=keep, create=True) as self.leapt, \
                mock.patch(D100, side_effect=list(d100)) as self.d100, \
                mock.patch(LEAP_DIE, return_value=die, create=True) as self.die, \
                mock.patch(DIE, return_value=1):
            melee._beat(self.wolf, marker)
        return self.records[0] if self.records else None

    def leap(self, d100=WON, die=2, target=None):
        """The wolf's first beat; its record."""
        return self.act(self.fight(target), d100, die)


class TestTheOpening(_Leap):

    def test_the_first_act_is_the_leap_and_the_second_a_bite(self):
        # DRM114: a leap at every opening beat. The leap lost, so char2
        # stands at the second beat and a second leap would be allowed.
        marker = self.fight()
        record = self.act(marker, LOST)
        self.assertIsNotNone(record)
        self.exchange.assert_not_called()
        self.now = START + WOLF_BEAT
        self.act(marker)
        self.leapt.assert_not_called()
        self.exchange.assert_called_once_with(self.wolf, self.char2)

    def test_the_leap_spends_one_combat_action(self):
        # DRM116: no Combat Action spent.
        self.leap(LOST)
        self.assertEqual(melee.actions_left(self.wolf), 1)

    def test_a_wolf_with_no_combat_action_left_does_not_leap(self):
        marker = self.fight()
        self.drain(self.wolf)
        self.assertIsNone(melee.leap(self.wolf, self.char2))
        self.assertFalse(melee.lies(self.char2))
        self.assertEqual(melee.actions_left(self.char2), 2)

    def test_a_fight_begun_without_a_leap_bites_first(self):
        self.act(self.fight(leap=False), WON)
        self.leapt.assert_not_called()
        self.exchange.assert_called_once_with(self.wolf, self.char2)

    def test_begin_writes_no_leap_by_default(self):
        with mock.patch(DIE, return_value=5):
            melee.begin(self.char1, self.char2)
        self.assertFalse(melee.intent_of(self.char1).leap)

    def test_engage_hands_begin_the_species_answer(self):
        # The task's red: before DR-T22 the wolf's first act is a bite.
        with mock.patch(DIE, return_value=5):
            marker = creature_turn._engage(self.wolf, self.char2)
        self.act(marker, WON)
        self.exchange.assert_not_called()
        self.leapt.assert_called_once_with(self.wolf, self.char2)

    def test_engage_for_a_species_that_does_not_leap(self):
        self.wolf.leaps = False
        with mock.patch(DIE, return_value=5):
            creature_turn._engage(self.wolf, self.char2)
        self.assertFalse(melee.intent_of(self.wolf).leap)


class TestTheTest(_Leap):

    def test_won_the_target_lies_for_one_and_the_die(self):
        # DRM118: the 1D3 not added.
        record = self.leap(WON, die=3)
        self.assertTrue(record.won)
        self.assertTrue(melee.lies(self.char2))
        self.assertEqual(self.char2.ndb.melee_prone_until, START + 4 * CHAR_BEAT)
        self.assertEqual((record.extra, record.fell), (3, True))
        self.die.assert_called_once_with(3)

    def test_won_the_fall_takes_its_combat_actions(self):
        # Evade's one, then 1 + 2 of the one left: none.
        self.leap(WON, die=2)
        self.assertEqual(melee.actions_left(self.char2), 0)

    def test_lost_the_target_keeps_its_feet(self):
        record = self.leap(LOST)
        self.assertFalse(record.won)
        self.assertFalse(melee.lies(self.char2))
        self.assertEqual((record.extra, record.fell), (0, False))
        self.die.assert_not_called()

    def test_a_stalemate_keeps_its_feet(self):
        record = self.leap(BOTH_FAIL)
        self.assertFalse(record.won)
        self.assertFalse(melee.lies(self.char2))

    def test_athletics_against_evade_with_the_modifiers(self):
        with mock.patch("world.skillcheck.opposed_check",
                        wraps=skillcheck.opposed_check) as contest, \
                mock.patch.object(self.char2, "physical_modifier", return_value=-10):
            record = self.leap(WON)
        contest.assert_called_once_with(80, DODGE, 0, -10)
        self.assertEqual((record.defence, record.attack["target"]), (EVADE, 80))

    def test_no_damage(self):
        with mock.patch.object(self.char2, "apply_health_damage") as door:
            self.leap(WON)
        door.assert_not_called()
        self.exchange.assert_not_called()

    def test_evades_price_on_the_target(self):
        self.leap(LOST)
        self.assertEqual(self.char2.ndb.melee_hold_until, START + CHAR_BEAT)

    def test_a_target_with_no_combat_action_meets_the_athletics_alone(self):
        self.drain(self.char2)
        record = self.leap((30,))
        self.assertEqual((record.defence, record.defended), (NONE, None))
        self.assertTrue(melee.lies(self.char2))
        self.assertIsNone(self.char2.ndb.melee_hold_until)

    def test_with_no_combat_action_and_the_athletics_failed(self):
        self.drain(self.char2)
        record = self.leap((90,))
        self.assertFalse(record.won)
        self.assertFalse(melee.lies(self.char2))


class TestTheShield(_Leap):

    def test_a_ready_shield_parries_in_evades_place(self):
        # DRM117: the shield not read.
        shield = self.hold(self.char2, "target_shield", hand="left", value=DODGE)
        with mock.patch("world.gear.wear_weapon") as wear:
            record = self.leap(LOST)
        self.assertEqual((record.defence, record.shield), (PARRY, shield))
        self.assertFalse(melee.lies(self.char2))
        self.assertIsNone(self.char2.ndb.melee_hold_until)     # no Evade's price
        wear.assert_not_called()

    def test_the_shield_parries_with_its_styles_value(self):
        self.hold(self.char2, "target_shield", hand="left", value=25)
        with mock.patch("world.skillcheck.opposed_check",
                        wraps=skillcheck.opposed_check) as contest:
            record = self.leap((30, 20))
        self.assertEqual(contest.call_args.args[:2], (80, 25))
        self.assertTrue(record.won)                    # both succeed: 30 over 20

    def test_a_shield_that_fails_lets_the_target_fall(self):
        self.hold(self.char2, "target_shield", hand="left", value=DODGE)
        record = self.leap(WON)
        self.assertEqual(record.defence, PARRY)
        self.assertTrue(melee.lies(self.char2))

    def test_a_club_is_no_shield(self):
        self.hold(self.char2, "club", value=DODGE)
        record = self.leap(LOST)
        self.assertEqual((record.defence, record.shield), (EVADE, None))


class TestWhoIsNotLeaptAt(_Leap):

    def test_a_target_of_twice_the_siz_is_bitten(self):
        self.set_stats(self.char2, siz=20)
        self.assertIsNone(self.leap(WON))
        self.exchange.assert_called_once_with(self.wolf, self.char2)
        self.assertFalse(melee.intent_of(self.wolf).leap)

    def test_one_under_twice_the_siz_is_leapt_at(self):
        self.set_stats(self.char2, siz=19)
        self.assertIsNotNone(self.leap(WON))
        self.exchange.assert_not_called()

    def test_a_target_that_lies_is_bitten_and_never_leapt_at_after(self):
        melee.fall(self.char2)
        marker = self.fight()
        self.act(marker, WON)
        self.leapt.assert_not_called()
        self.exchange.assert_called_once_with(self.wolf, self.char2)
        self.now = START + 2 * CHAR_BEAT
        self.assertFalse(melee.lies(self.char2))                 # premise
        self.act(marker, WON)
        self.leapt.assert_not_called()

    def test_a_wolf_that_lies_bites_and_never_leaps_after(self):
        # DRM140: the attacker not asked (OQ-DR11).
        marker = self.fight()
        melee.fall(self.wolf)
        self.assertTrue(melee.lies(self.wolf))                   # premise
        self.act(marker, WON)
        self.leapt.assert_not_called()
        self.exchange.assert_called_once_with(self.wolf, self.char2)
        self.assertFalse(melee.intent_of(self.wolf).leap)
        self.now = START + 2 * WOLF_BEAT
        self.assertFalse(melee.lies(self.wolf))                  # premise
        self.act(marker, WON)
        self.leapt.assert_not_called()

    def test_a_helpless_target_is_bitten(self):
        with mock.patch.object(type(self.char2), "is_helpless", return_value=True):
            self.assertIsNone(self.leap(WON))
        self.exchange.assert_called_once()


class TestOneAFight(_Leap):

    def test_a_new_fight_leaps_again(self):
        self.leap(LOST)
        timed_actions.claim(self.wolf, timed_actions.is_busy(self.wolf).marker)
        self.now = START + 10 * WOLF_BEAT
        record = self.leap(LOST)
        self.assertIsNotNone(record)
        self.exchange.assert_not_called()

    def test_a_change_of_target_after_the_leap_is_no_new_opening(self):
        # DRM120: a leap after a change of target in one fight.
        marker = self.fight()
        self.act(marker, LOST)
        self.char1.location = self.room1
        melee.turn_to(self.wolf, self.char1)
        self.assertFalse(melee.intent_of(self.wolf).leap)
        self.now = START + WOLF_BEAT
        self.act(marker)
        self.leapt.assert_not_called()
        self.exchange.assert_called_once_with(self.wolf, self.char1)


class TestTheLines(_Leap):

    def setUp(self):
        super().setUp()
        self.char1.location = self.room1

    def test_won(self):
        marker = self.fight()
        with heard(self.char1, self.char2) as seen:
            self.act(marker, WON)
        self.assertEqual(seen[self.char2], ["The wolf leaps at you.", "You go down under it."])
        self.assertEqual(len(seen[self.char1]), 1, seen[self.char1])
        self.assertTrue(seen[self.char1][0].endswith(" goes down."), seen[self.char1])

    def test_lost(self):
        marker = self.fight()
        with heard(self.char1, self.char2) as seen:
            self.act(marker, LOST)
        self.assertEqual(seen[self.char2][:2], ["The wolf leaps at you.", "You keep your feet."])
        self.assertEqual(seen[self.char1], [])

    def test_parried(self):
        self.hold(self.char2, "target_shield", hand="left", value=DODGE)
        marker = self.fight()
        with heard(self.char1, self.char2) as seen:
            self.act(marker, LOST)
        self.assertEqual(seen[self.char2][:2], ["The wolf leaps at you.", "You keep your feet."])
        self.assertEqual(seen[self.char1], [])


class TestTheLesson(_Leap):

    def test_an_evade_that_won_teaches_evade(self):
        with mock.patch.object(type(self.char2), "attempt_skill_improvement",
                               return_value=None) as lesson:
            record = self.leap(LOST)
        lesson.assert_called_once_with("evade", record.defended)

    def test_a_shield_that_won_teaches_its_style(self):
        self.hold(self.char2, "target_shield", hand="left", value=DODGE)
        style = melee.fighting_with(self.char2).style
        with mock.patch.object(type(self.char2), "attempt_skill_improvement",
                               return_value=None) as lesson:
            record = self.leap(LOST)
        lesson.assert_called_once_with(style, record.defended)

    def test_a_leap_won_teaches_nothing(self):
        with mock.patch.object(type(self.char2), "attempt_skill_improvement",
                               return_value=None) as lesson:
            self.leap(WON)
        lesson.assert_not_called()

    def test_a_stalemate_teaches_nothing(self):
        with mock.patch.object(type(self.char2), "attempt_skill_improvement",
                               return_value=None) as lesson:
            self.leap(BOTH_FAIL)
        lesson.assert_not_called()

"""
Tests for the sleeper and the others (Sleep and Bedroll NI-T5, NID4): a body
that sleeps is helpless, is seen to sleep, and danger or a friend wakes it.
`tests/test_sleeping.py` has the sleep itself and `tests/test_collapse.py` the
one that cannot be ended.

Each class presses one bug:

    TestHelpless        a sleeper that defends itself as if awake, and a
                        statue's record read as a sleeper's
    TestTheBlow         a sleeper that is never woken, or is woken before the
                        blow has asked its last question; a second blow that
                        is a critical too, or finds the body surprised
    TestWhatABlowTells  a body told of as waking that is struck senseless or
                        dead, or told so before the blow that woke it
    TestHunger          hunger that wakes, or a death in sleep told as a waking
    TestTheWarning      a warning read by a body that sleeps on, a collapsed
                        one that gets up by it, a sleeper chosen before one
                        who stands
    TestWakeAnother     `wake <name>` that wakes whoever cannot be, reaches
                        another room, or is typed in one's own sleep
    TestTheWord         *sleeping* shown for a statue, for one who has just
                        lain down, or hidden by a lighter word
    TestTheRoomIsTold   a panel left with yesterday's word, or sent one that
                        the memo had kept
    TestTheWeather      rain, hunger and cold that stand still for a sleeper,
                        and a cold that wakes

In the fights the wolf strikes char1, every character has a player, and the
dice are the test's. `_weapon_damage` is patched, so no blow lays a body out
unless the test says so.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_sleeper_and_others
"""

from unittest import mock

from evennia import create_object
from evennia.utils.ansi import strip_ansi
from evennia.utils.test_resources import EvenniaTest

from commands.consumption_commands import CmdWake
from tests.names_fixture import describe
from tests.test_client_state import _awake
from tests.test_collapse import CollapseTestBase
from tests.test_creature_turn_prey import LINE, _Prey
from tests.test_fight_beat import DIE, heard
from tests.test_fight_exchange import CHEST, D100, WHERE
from tests.test_fight_leave import _accounts
from tests.test_shelter import _Shelter
from tests.test_sleeping import SEEN, SleepTestBase
from tests.test_work_command import captured_messages
from world import (
    creature_turn, fight, sleep, survival_ticker, thermal, timed_actions, wet,
    wounds)

CHARACTER = "typeclasses.characters.Character"
STARTLED = "You start awake."
GETS_UP = "wakes and gets up"


def _said(seen):
    """What was said, without colour; a push to the panel has no text."""
    return [strip_ansi(line) for line in seen if line]


def _wound(**changes):
    """One wound in the door's answer, in `wounds.damage`'s keys."""
    return {"location": "chest", "level": wounds.SERIOUS, "state": None,
            "unconscious": False, "minutes": None, "clock": False, "test": None,
            **changes}


class TestHelpless(SleepTestBase):

    def test_awake(self):
        self.assertFalse(self.char1.is_helpless())

    def test_asleep(self):
        self.lie_down(40)
        self.assertIs(self.char1.is_helpless(), True)

    def test_awake_again(self):
        self.lie_down(40)
        sleep.get_up(self.char1)
        self.assertFalse(self.char1.is_helpless())

    def test_a_record_with_no_player_is_no_sleeper(self):
        # What a statue will carry from the night away (NI-T7).
        self.lie_down(40)
        with mock.patch.object(type(self.char1), "has_account",
                               new_callable=mock.PropertyMock, return_value=False):
            self.assertFalse(self.char1.is_helpless())


class _Sleeper(_Prey):
    """char1 asleep in the wolf's room; char2 in the next, until it is asked in."""

    def setUp(self):
        super().setUp()
        describe(self.char1, self.char2)
        for target in ("world.sleep.delay",):
            patcher = mock.patch(target)
            patcher.start()
            self.addCleanup(patcher.stop)
        self.char2.location = self.room2
        self.walk_in(self.char1)
        self.asleep(self.char1)

    def asleep(self, body):
        body.traits.fatigue.current = 40
        sleep.lie_down(body)
        self.assertTrue(sleep.is_asleep(body))                  # premise

    def collapsed(self, body):
        sleep.rouse(body)
        body.traits.fatigue.current = 0
        body.collapse()
        self.assertTrue(body.db.collapsed)                      # premise

    def blow(self, d100=(), damage=1, door=None, attacker=None, how=fight.HOW_BLOW,
             say=True):
        """
        One exchange with char1 and its lines; the record. `door` is what
        `wounds.damage` answers, its own answer when None.
        """
        attacker = attacker or self.wolf
        answer = mock.patch("world.wounds.damage", return_value=door) if door \
            else mock.patch("world.wounds.damage", wraps=wounds.damage)
        with mock.patch(D100, side_effect=list(d100)) as self.d100, \
                mock.patch(WHERE, return_value=CHEST), \
                mock.patch("world.fight._weapon_damage", return_value=damage), \
                mock.patch("world.fight._damage_modifier", return_value=0), \
                mock.patch("world.wounds.delay"), answer, \
                heard(self.char1, self.char2) as seen:
            room = self.char1.location
            record = fight.exchange(attacker, self.char1, how=how)
            if say:
                fight._say(attacker, self.char1, record, room)
        self.mine = _said(seen[self.char1])
        self.theirs = _said(seen[self.char2])
        return record


class TestTheBlow(_Sleeper):

    def test_the_first_is_a_critical_with_no_roll_and_wakes(self):
        record = self.blow()
        self.d100.assert_not_called()
        self.assertEqual((record.defence, record.hit, record.levels),
                         (fight.HELPLESS, True, 2))
        self.assertTrue(record.woke)
        self.assertFalse(sleep.is_asleep(self.char1))
        self.assertIsNone(timed_actions.is_busy(self.char1))

    def test_the_second_is_rolled_against_a_body_that_defends(self):
        self.blow()
        self.now += fight.ROUND_SECONDS
        record = self.blow(d100=(90, 20))
        self.assertEqual(self.d100.call_count, 2)
        self.assertEqual((record.defence, record.hit, record.woke),
                         (fight.EVADE, False, False))

    def test_the_woken_is_not_surprised(self):
        self.blow()
        self.assertIsNone(getattr(self.char1.ndb, fight._SURPRISED, None))
        self.assertEqual(fight.modifiers(self.wolf, self.char1, None).attack, 0)

    def test_a_blow_with_no_weight_behind_it_wakes_too(self):
        record = self.blow(damage=0)
        self.assertEqual(record.through, 0)                     # premise
        self.assertFalse(sleep.is_asleep(self.char1))

    def test_a_shot_that_misses_wakes(self):
        # Player against player is closed, so no shot falls on a sleeper yet.
        sling = mock.Mock(wraps=None)
        shooting = fight.ShootingWith(style=None, launcher=sling, projectile=sling)
        with mock.patch("world.fight.shooting_with", return_value=shooting), \
                mock.patch("world.fight._skill_value", return_value=50), \
                mock.patch("world.fight.modifiers",
                           return_value=fight.Modifiers(0, 0, False)), \
                mock.patch("world.fight.gear.ammunition", return_value={"spent": False}), \
                mock.patch("world.fight.gear.wear_weapon"):
            record = self.blow(d100=(80,), how=fight.HOW_SHOT, say=False)
        self.assertEqual((record.defence, record.hit), (fight.HELPLESS, False))
        self.assertTrue(record.woke)
        self.assertFalse(sleep.is_asleep(self.char1))

    def test_a_shot_has_the_helpless_bodys_ten(self):
        self.assertEqual(
            fight._target_condition(self.char2, self.char1, None, None), (10, 0))

    def test_the_blow_that_wakes_does_not_fell(self):
        # A leg made useless lays a body that stands on the ground; this one
        # lies already, and is on its feet after the blow.
        leg = _wound(location="left_leg", state=wounds.DISABLED)
        record = self.blow(door={"dies": False, "wounds": [leg]})
        self.assertEqual(record.fell, ())
        self.assertFalse(fight.lies(self.char1))
        self.assertTrue(record.woke)

    def test_nor_does_the_weight_of_it(self):
        with mock.patch("world.fight._knockback_due", return_value=True):
            record = self.blow()
        self.assertIsNone(record.knockback)
        self.assertEqual(record.fell, ())

    def test_a_collapsed_body_sleeps_on(self):
        self.collapsed(self.char1)
        for _ in range(2):
            record = self.blow()
            self.assertEqual((record.defence, record.woke), (fight.HELPLESS, False))
            self.assertTrue(sleep.is_asleep(self.char1))
            self.assertTrue(self.char1.db.collapsed)
            self.now += fight.ROUND_SECONDS
        self.assertNotIn(STARTLED, self.mine)

    def test_a_blow_wakes_nobody_who_is_awake(self):
        sleep.rouse(self.char1)
        record = self.blow(d100=(90, 20))
        self.assertFalse(record.woke)
        self.assertNotIn(STARTLED, self.mine)

    def test_a_creature_is_struck_as_before(self):
        rabbit = self.rabbit()
        with mock.patch(D100, side_effect=[90, 20]):
            self.assertFalse(fight.exchange(self.wolf, rabbit).woke)

    def test_a_sleeper_is_bitten_and_not_leapt_at(self):
        with mock.patch(DIE, return_value=5):
            marker = fight.begin(self.wolf, self.char1, leap=True)
        with mock.patch("world.fight.leap") as leap, \
                mock.patch("world.fight._weapon_damage", return_value=1), \
                mock.patch("world.fight._damage_modifier", return_value=0), \
                mock.patch(WHERE, return_value=CHEST), \
                mock.patch("world.fight._stands_off", return_value=False):
            fight._beat(self.wolf, marker)
        leap.assert_not_called()
        self.assertFalse(sleep.is_asleep(self.char1))

    def test_one_who_walks_as_the_blow_falls_has_woken(self):
        # `disengage` asks after the free exchange whether the body can go.
        with mock.patch(DIE, return_value=5):
            fight.begin(self.wolf, self.char1)
        with mock.patch("world.fight._weapon_damage", return_value=1), \
                mock.patch("world.fight._damage_modifier", return_value=0), \
                mock.patch(WHERE, return_value=CHEST):
            self.assertTrue(fight.disengage(self.char1))
        self.assertFalse(sleep.is_asleep(self.char1))


class TestWhatABlowTells(_Sleeper):

    def setUp(self):
        super().setUp()
        self.char2.location = self.room1

    def test_the_blow_comes_first_and_then_the_waking(self):
        self.blow()
        self.assertEqual(len(self.mine), 2, self.mine)
        self.assertIn("The wolf", self.mine[0])
        self.assertEqual(self.mine[1], STARTLED)
        self.assertEqual(len(self.theirs), 2, self.theirs)
        self.assertIn("The wolf", self.theirs[0])
        self.assertIn(GETS_UP, self.theirs[1])

    def test_the_exchange_says_nothing_itself(self):
        self.blow(say=False)
        self.assertEqual((self.mine, self.theirs), ([], []))

    def test_struck_senseless_it_has_not_woken(self):
        wound = _wound(location="head", unconscious=True, minutes=10)
        record = self.blow(door={"dies": False, "wounds": [wound]})
        self.assertFalse(record.woke)
        self.assertFalse(sleep.is_asleep(self.char1))
        self.assertTrue(wounds.lies_senseless(self.char1))      # premise
        self.assertEqual(self.mine, [wounds.KNOCKED_OUT])
        self.assertNotIn(GETS_UP, "\n".join(self.theirs))

    def test_a_collapsed_body_struck_senseless_lies_there_by_the_wound_alone(self):
        # Else it would come to with the flag on and no sleep.
        self.collapsed(self.char1)
        wound = _wound(location="head", unconscious=True, minutes=10)
        self.blow(door={"dies": False, "wounds": [wound]})
        self.assertFalse(self.char1.attributes.has("collapsed"))
        self.assertFalse(sleep.is_asleep(self.char1))
        self.assertEqual(self.mine, [wounds.KNOCKED_OUT])

    def test_killed_it_has_not_woken(self):
        record = self.blow(door={"dies": True, "wounds": []})
        self.assertFalse(record.woke)
        self.assertFalse(sleep.is_asleep(self.char1))
        self.assertNotIn(STARTLED, self.mine)
        room = "\n".join(self.theirs)
        self.assertIn("gives a last shudder and is still.", room)
        self.assertNotIn("sinks to the ground", room)
        self.assertNotIn(GETS_UP, room)

    def glancing(self):
        self.blow(door={"dies": False, "wounds": [_wound(glancing=True)]})
        return "\n".join(self.mine)

    def test_a_body_that_slept_did_not_twist_aside(self):
        said = self.glancing()
        self.assertIn("that should have broken you only wounds", said)
        self.assertNotIn("You twist", said)

    def test_nor_did_one_that_had_collapsed(self):
        self.collapsed(self.char1)
        self.assertNotIn("You twist", self.glancing())


class TestHunger(SleepTestBase):
    """What is no blow: hunger's damage, and the death it ends in."""

    def hurt(self, door):
        with mock.patch("world.wounds.damage", return_value=door), \
                mock.patch("world.wounds.delay"), \
                captured_messages(self.char1) as mine, captured_messages(self.char2) as room:
            self.char1.apply_health_damage(1, location=wounds.ALL, source="survival")
        return _said(mine), "\n".join(_said(room))

    def setUp(self):
        super().setUp()
        self.lie_down(40, 20)

    def test_it_does_not_wake(self):
        mine, _ = self.hurt({"dies": False, "wounds": []})
        self.assertEqual(mine, [])
        self.assertTrue(sleep.is_asleep(self.char1))

    def test_a_death_in_sleep_is_no_waking(self):
        mine, room = self.hurt({"dies": True, "wounds": []})
        self.assertNotIn(STARTLED, mine)
        self.assertNotIn(GETS_UP, room)
        self.assertIn("gives a last shudder and is still.", room)
        self.assertFalse(sleep.is_asleep(self.char1))

    def test_what_was_slept_is_logged_all_the_same(self):
        self.world.run(75)
        self.hurt({"dies": True, "wounds": []})
        [line] = self.log_lines()
        self.assertEqual((line["hours"], line["after"]), (1.0, 50))

    def test_knocked_out_in_sleep_is_no_waking(self):
        wound = _wound(location="head", unconscious=True, minutes=10)
        mine, room = self.hurt({"dies": False, "wounds": [wound]})
        self.assertEqual(mine, [wounds.KNOCKED_OUT])
        self.assertNotIn(GETS_UP, room)
        self.assertFalse(sleep.is_asleep(self.char1))
        self.assertIsNone(timed_actions.is_busy(self.char1))

    def test_one_awake_still_sinks_to_the_ground(self):
        sleep.rouse(self.char1)
        _, room = self.hurt({"dies": True, "wounds": []})
        self.assertIn("sinks to the ground and does not get up.", room)


class TestTheWarning(_Sleeper):

    def test_it_wakes_before_it_is_read(self):
        self.look()
        self.assertEqual(_said(self.seen[self.char1]), [STARTLED, LINE])
        self.assertFalse(sleep.is_asleep(self.char1))

    def test_the_room_sees_it_get_up(self):
        witness = create_object(CHARACTER, key="Char3", location=self.room1)
        self.addCleanup(lambda: witness.pk and witness.delete())
        witness.ndb.creature_came_in = None
        with heard(witness) as seen:
            creature_turn.warn(self.wolf, self.char1)
        self.assertIn(GETS_UP, "\n".join(_said(seen[witness])))

    def test_it_has_the_round_that_anyone_awake_has(self):
        self.look()
        [(seconds, callback, _, prey, _)] = self.warning_calls()
        self.assertEqual((seconds, callback, prey),
                         (5, creature_turn._after_warning, self.char1))
        with mock.patch(DIE, return_value=5):
            self.assertIs(self.fire_warning(), self.char1)
        record = self.blow(d100=(90, 20))
        self.assertEqual(record.defence, fight.EVADE)

    def test_a_collapsed_body_reads_it_and_sleeps_on(self):
        self.collapsed(self.char1)
        self.look()
        self.assertEqual(_said(self.seen[self.char1]), [LINE])
        self.assertTrue(sleep.is_asleep(self.char1))
        self.assertTrue(self.char1.db.collapsed)

    def test_one_it_has_met_is_not_warned_and_sleeps_on(self):
        creature_turn._remember(self.wolf, self.char1)
        with mock.patch(DIE, return_value=5):
            self.look()
        said = "\n".join(_said(self.seen[self.char1]))
        self.assertIn("The wolf goes for you.", said)
        self.assertNotIn(STARTLED, said)
        self.assertTrue(sleep.is_asleep(self.char1))
        self.assertEqual(self.blow().defence, fight.HELPLESS)
        self.assertFalse(sleep.is_asleep(self.char1))

    def test_a_creature_that_may_not_warn_wakes_nobody(self):
        with mock.patch(DIE, return_value=5):
            fight.begin(self.wolf, self.char2)
        self.assertIsNone(creature_turn.warn(self.wolf, self.char1))
        self.assertTrue(sleep.is_asleep(self.char1))

    def test_one_who_stands_is_chosen_before_a_sleeper(self):
        self.walk_in(self.char2)
        self.char1.ndb.creature_came_in = (self.room1, 10 ** 9)     # the last in
        self.assertIs(self.choose(), self.char2)
        self.look()
        self.assertEqual(_said(self.seen[self.char2]), [LINE])
        self.assertTrue(sleep.is_asleep(self.char1))

    def test_of_two_sleepers_one_is_warned_and_woken(self):
        self.walk_in(self.char2)
        self.asleep(self.char2)
        self.look()
        self.assertFalse(sleep.is_asleep(self.char2))
        self.assertTrue(sleep.is_asleep(self.char1))


class TestWakeAnother(CollapseTestBase):
    """char2 types; char1 is *a weathered woman*. char3 looks on."""

    def setUp(self):
        super().setUp()
        patcher = _accounts(self.char1)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.char3 = create_object(CHARACTER, key="Char3", location=self.room1)
        self.char3.sdesc.add("a bald man")

    def wake(self, text="woman"):
        """What the one who types, char1 and char3 read."""
        with heard(self.char1, self.char3) as seen:
            typed = self.call(CmdWake(), text, caller=self.char2)
        return typed, _said(seen[self.char1]), _said(seen[self.char3])

    def refused(self, line, text="woman"):
        typed, mine, room = self.wake(text)
        self.assertEqual(typed, line)
        self.assertEqual((mine, room), ([], []))

    def test_a_stranger_wakes_a_sleeper(self):
        self.lie_down(40, 20)
        self.world.run(75)
        shaker = strip_ansi(self.char2.get_display_name(self.char1))
        typed, mine, room = self.wake()
        self.assertEqual(typed, "You shake a weathered woman awake.")
        self.assertEqual(mine, [f"{shaker[0].upper()}{shaker[1:]} shakes you awake."])
        self.assertEqual(
            room, [f"{shaker[0].upper()}{shaker[1:]} shakes a weathered woman awake."])
        self.assertFalse(sleep.is_asleep(self.char1))
        self.assertIsNone(timed_actions.is_busy(self.char1))
        self.assertEqual(self.gauge.current, 50)

    def test_by_the_name_one_has_given(self):
        self.char2.recog.add(self.char1, "Bria")
        self.lie_down(40)
        self.assertEqual(self.wake("bria")[0], "You shake Bria awake.")
        self.assertFalse(sleep.is_asleep(self.char1))

    def test_by_the_word_others_see(self):
        self.char1.db.appearance = {"sex": "female", "age": "adult", "feature": "freckled"}
        self.lie_down(40)
        self.assertIn("awake", self.wake("sleeping")[0])
        self.assertFalse(sleep.is_asleep(self.char1))

    def test_awake(self):
        self.refused("A weathered woman is already awake.")

    def test_awake_at_a_chore_keeps_the_chore(self):
        self.body(40)
        self.char1.start_resting()
        self.refused("A weathered woman is already awake.")
        self.assertEqual(timed_actions.is_busy(self.char1).key, "rest")

    def test_collapsed(self):
        self.fall()
        self.refused("You shake a weathered woman, but they will not wake yet.")
        self.assert_down()

    def test_collapsed_with_no_sleep_yet(self):
        self.char1.db.collapsed = True
        self.refused("You shake a weathered woman, but they will not wake yet.")

    def test_after_the_collapse_it_may_be_woken(self):
        self.fall()
        self.world.run(15)
        self.assertEqual(self.wake()[0], "You shake a weathered woman awake.")
        self.assert_up()

    def test_senseless(self):
        with mock.patch("world.wounds.delay"):
            wounds.knock_out(self.char1, "head", 10)
        self.refused("A weathered woman lies senseless. Shaking will not help.")
        self.assertTrue(wounds.lies_senseless(self.char1))

    def test_a_statue(self):
        with mock.patch.object(type(self.char1), "has_account",
                               new=property(lambda char: char is not self.char1)):
            self.char1.db.sleep = {"at": 0, "seconds": 0, "bedded": False, "bedding": None}
            self.refused("Stone does not wake.")
            self.assertTrue(self.char1.attributes.has("sleep"))

    def test_what_is_no_person(self):
        from evennia.prototypes.spawner import spawn

        rabbit = spawn("rabbit")[0]
        rabbit.location = self.room1
        self.refused("You cannot wake the rabbit.", "rabbit")
        self.obj1.key = "pebble"
        self.obj1.location = self.room1
        self.refused("You cannot wake pebble.", "pebble")

    def test_another_room(self):
        self.lie_down(40)
        self.char2.location = self.room2
        typed, mine, room = self.wake()
        self.assertNotIn("You shake", typed)
        self.assertEqual((mine, room), ([], []))
        self.assertTrue(sleep.is_asleep(self.char1))

    def test_not_from_ones_own_sleep(self):
        self.lie_down(40)
        self.char2.traits.fatigue.current = 40
        sleep.lie_down(self.char2)
        self.assertTrue(sleep.is_asleep(self.char2))            # premise
        self.refused("You are asleep yourself. wake alone gets you up.")
        self.assertTrue(sleep.is_asleep(self.char1))
        self.assertTrue(sleep.is_asleep(self.char2))

    def test_not_from_a_collapse(self):
        self.lie_down(40)
        self.char2.traits.fatigue.current = 0
        self.char2.collapse()
        self.refused("Your eyes will not open yet.")
        self.assertTrue(sleep.is_asleep(self.char1))

    def test_oneself(self):
        self.char2.traits.fatigue.current = 40
        sleep.lie_down(self.char2)
        self.assertTrue(self.wake("me")[0].startswith("You wake, and get to your feet."))
        self.assertFalse(sleep.is_asleep(self.char2))


class _Seen(SleepTestBase):
    """char1 as others read it, composed from facts."""

    AWAKE = "a lean, freckled woman"
    ASLEEP = "a sleeping, lean, freckled woman"

    def setUp(self):
        super().setUp()
        self.char1.db.appearance = {"sex": "female", "age": "adult", "feature": "freckled"}
        self.char1.stats.siz.base = 11
        self.char1.sdesc.forget()

    def read(self):
        """Composed anew; `TestTheRoomIsTold` has the memo."""
        self.char1.sdesc.forget()
        return self.char1.sdesc.get()

    def heard_by_char2(self, act):
        with heard(self.char2) as seen:
            act()
        return _said(seen[self.char2])


class TestTheWord(_Seen):

    def test_asleep_and_awake(self):
        self.body(40)
        self.assertEqual(self.read(), self.AWAKE)
        self.lie_down()
        self.assertEqual(self.read(), self.ASLEEP)
        sleep.get_up(self.char1)
        self.assertEqual(self.read(), self.AWAKE)

    def test_a_collapsed_body(self):
        self.body(0, 20)
        self.char1.collapse()
        self.assertEqual(self.read(), self.ASLEEP)

    def test_after_the_wounds_and_before_the_rest(self):
        self.lie_down(5)
        self.char1.db.wet = wet.MOST
        self.assertEqual(self.read(), self.ASLEEP)
        self.char1.db.wound_clocks = {"left_arm": 2_000_000_000.0}
        self.assertEqual(self.read(), "a bleeding, lean, freckled woman")

    def test_a_statue_has_none(self):
        self.lie_down(40)
        with mock.patch.object(type(self.char1), "has_account",
                               new_callable=mock.PropertyMock, return_value=False):
            self.assertEqual(self.read(), self.AWAKE)

    def test_one_who_lies_down_is_not_asleep_yet(self):
        self.body(40)
        self.assertEqual(self.heard_by_char2(self.lie_down),
                         ["A lean, freckled woman lies down to sleep."])

    def test_one_who_falls_is_not_asleep_yet(self):
        self.body(0, 20)
        [line] = self.heard_by_char2(self.char1.collapse)
        self.assertIn("sways and goes down", line)
        self.assertNotIn("sleeping", line)

    def test_one_who_wakes_is_awake(self):
        self.lie_down(40)
        self.assertEqual(self.heard_by_char2(lambda: sleep.get_up(self.char1)),
                         ["A lean, freckled woman wakes and gets up."])

    def look(self, looker):
        return strip_ansi(self.char1.return_appearance(looker))

    def test_a_look_says_it_to_one_who_has_a_name_for_the_body(self):
        self.char2.recog.add(self.char1, "Bria")
        self.body(40)
        self.assertNotIn("asleep", self.look(self.char2))
        self.lie_down()
        self.assertIn("She is asleep.", self.look(self.char2))

    def test_and_to_the_sleeper(self):
        self.lie_down(40)
        self.assertIn("You are asleep.", self.look(self.char1))


class TestTheRoomIsTold(_Seen):

    def pushed(self, act):
        """The name the panel would be sent for each push the act asks for."""
        names = []
        with mock.patch("world.sleep.client_state.push_room_soon",
                        side_effect=lambda room: names.append(
                            (room, self.char1.sdesc.get()))):
            act()
        return names

    def test_when_it_lies_down(self):
        # `read` keeps the waking text in the memo, as a look just before does.
        self.body(40)
        self.assertEqual(self.read(), self.AWAKE)
        self.assertEqual(self.pushed(self.lie_down), [(self.room1, self.ASLEEP)])

    def test_when_it_falls(self):
        self.body(0, 20)
        self.read()
        self.assertEqual(self.pushed(self.char1.collapse), [(self.room1, self.ASLEEP)])

    def test_when_it_wakes(self):
        self.lie_down(40)
        self.assertEqual(self.read(), self.ASLEEP)
        self.assertEqual(self.pushed(lambda: sleep.get_up(self.char1)),
                         [(self.room1, self.AWAKE)])

    def test_when_it_is_woken_or_lost(self):
        for act in (sleep.rouse, sleep.startle, sleep.lose):
            self.lie_down(40)
            self.assertEqual(self.read(), self.ASLEEP)
            self.assertEqual(self.pushed(lambda: act(self.char1)),
                             [(self.room1, self.AWAKE)], act)

    def test_not_at_each_reckoning(self):
        self.lie_down(40, 20)
        self.assertEqual(self.pushed(lambda: self.world.run(60)), [])

    def test_a_body_that_is_nowhere(self):
        self.lie_down(40)
        self.char1.location = None
        sleep.rouse(self.char1)
        self.assertFalse(sleep.is_asleep(self.char1))


class TestTheWeather(_Shelter, EvenniaTest):
    """char1 asleep in the field, in the rain."""

    def setUp(self):
        super().setUp()
        for target in ("world.sleep.delay", "world.timed_actions.delay"):
            patcher = mock.patch(target)
            patcher.start()
            self.addCleanup(patcher.stop)
        self._stack.enter_context(_awake(self.char1, mock.Mock()))
        self.char1.traits.fatigue.current = 40
        sleep.lie_down(self.char1)
        self.assertTrue(sleep.is_asleep(self.char1))            # premise

    def test_rain_wets_a_sleeper_in_the_open_and_not_under_a_shelter(self):
        self.assertEqual(self.after(), 10)
        self.shelter()
        self.assertEqual(self.after(), 4)
        self.assertTrue(sleep.is_asleep(self.char1))

    def test_hunger_and_thirst_go_on(self):
        hunger, thirst = (self.char1.traits.get(key) for key in ("hunger", "thirst"))
        hunger.current = thirst.current = 50
        survival_ticker._deplete_character(self.char1)
        self.assertLess(hunger.current, 50)
        self.assertLess(thirst.current, 50)

    def test_the_cold_is_read_and_does_not_wake(self):
        cold = thermal.Comfort("very cold", "cold", 3)
        with mock.patch("world.thermal.comfort_of", return_value=cold), \
                heard(self.char1) as seen:
            survival_ticker._deplete_character(self.char1)
        self.assertIn(thermal.WORSE["cold"][2], _said(seen[self.char1]))
        self.assertNotIn(STARTLED, _said(seen[self.char1]))
        self.assertTrue(sleep.is_asleep(self.char1))

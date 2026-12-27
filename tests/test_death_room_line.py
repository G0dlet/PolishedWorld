"""
What a room reads when a character dies in it (BACKLOG *A blow that kills a
player tells the room nothing*).

A fatal blow has no line of its own: the body's stands for it (Close Combat
ML5, MLD11). The body's was *You have died.*, to the dead alone, so whoever
stood there read neither the blow nor the death.

- **TestABlowThatKills** -- the wolf's real bite, char2 standing by: one line
  to the room and none of it to the dead; a body that lies already does not
  sink to the ground, whatever laid it down.
- **TestADeathWithoutABlow** -- hunger, through the survival tick, says the
  same; a wound's clock has said its own line, and the room reads one, not two.
- **TestWhenItIsSaid** -- while the body still stands there and before the
  corpse does, after the rest it broke; and a fault in it stops no death.

Red before green, against `02a037d`: every test that asks for a line finds an
empty room. The clock's test, the fault's and the one of a body that is
nowhere pass there, being what must not change.

    evennia test --settings settings.py tests.test_death_room_line
"""

from unittest import mock

from evennia.utils.test_resources import EvenniaTest

from typeclasses.corpse import PlayerCorpse
from world import fight, survival_ticker, wounds
from tests.names_fixture import describe
from tests.test_creature_turn_attack import _Attack
from tests.test_fight_beat import heard

SEEN = "A weathered woman"      # char1, as char2 reads it at the start of a line
# Written out, so that a change of the words is a decision and not a drift.
SINKS = " sinks to the ground and does not get up."
SHUDDERS = " gives a last shudder and is still."


def _deaths(lines):
    return [line for line in lines if line.endswith((SINKS, SHUDDERS))]


class TestABlowThatKills(_Attack):
    HEAD = 20                                                   # the d20's face

    def setUp(self):
        super().setUp()
        self.char1.db.hero_points = 0
        self.char1.db.respawn_location = self.room2
        self.char2.location = self.room1
        describe(self.char1)
        self.char1.db.body_damage = {"head": wounds.maxima_of(self.char1)["head"]}

    def killing_bite(self):
        """The bite as the beat says it; what the dead and the watcher read."""
        with self.dice(d100=(30, 95, 99), dice=(8,), where=self.HEAD):
            record = fight.exchange(self.wolf, self.char1)
            with heard(self.char1, self.char2) as seen:
                fight._say(self.wolf, self.char1, record, self.room1)
        self.assertTrue(record.outcome["dies"])                 # premise
        self.assertIs(self.char1.location, self.room2)          # premise
        return (self.seen[self.char1] + seen[self.char1],
                self.seen[self.char2] + seen[self.char2])

    def told(self):
        """
        The ending of each line of the death the watcher read. The ending
        alone: a stranger's name for a senseless body says that it is.
        """
        return [next(end for end in (SINKS, SHUDDERS) if line.endswith(end))
                for line in _deaths(self.killing_bite()[1])]

    def test_the_room_reads_one_line_and_the_dead_none(self):
        mine, theirs = self.killing_bite()
        self.assertEqual(_deaths(theirs), [SEEN + SINKS])
        self.assertEqual(_deaths(mine), [])
        self.assertTrue(any("You have died." in line for line in mine))   # receipt

    def test_a_senseless_body_does_not_sink(self):
        self.char1.db.wound_unconscious = {"location": "head", "until": wounds._now() + 600}
        self.assertTrue(wounds.lies_senseless(self.char1))      # premise
        self.assertEqual(self.told(), [SHUDDERS])

    def test_a_body_brought_down_does_not_sink(self):
        fight.fall(self.char1, extra=2, quiet=True)
        self.assertTrue(fight.lies(self.char1))                 # premise
        self.assertEqual(self.told(), [SHUDDERS])

    def test_a_collapsed_body_does_not_sink(self):
        self.char1.db.collapsed = True
        self.assertEqual(self.told(), [SHUDDERS])


class _Dying(EvenniaTest):
    """char1 in room1, char2 watching; it comes back in room2."""

    def setUp(self):
        super().setUp()
        self.char1.db.respawn_location = self.room2
        describe(self.char1, self.char2)

    def corpses(self):
        return [obj for obj in self.room1.contents if isinstance(obj, PlayerCorpse)]


class TestADeathWithoutABlow(_Dying):
    def test_hunger_says_the_same(self):
        self.char1.db.body_damage = {
            place: full * 2 - 1 for place, full in wounds.maxima_of(self.char1).items()}
        self.char1.db.starve_progress = 1
        self.char1.traits.hunger.current = 0
        with heard(self.char1, self.char2) as seen, \
                mock.patch("world.survival_ticker.apply_thermal_stress"):
            survival_ticker._deplete_character(self.char1)
        self.assertEqual(len(self.corpses()), 1)                # premise
        self.assertEqual(_deaths(seen[self.char2]), [SEEN + SINKS])
        self.assertEqual(_deaths(seen[self.char1]), [])

    def test_a_wounds_clock_is_told_once(self):
        now = wounds._now()
        self.char1.db.wound_clocks = {"left_arm": now - 1}
        with heard(self.char2) as seen:
            wounds._clock_due(self.char1, "left_arm", now - 1)
        self.assertEqual(len(self.corpses()), 1)                # premise
        self.assertEqual(_deaths(seen[self.char2]), [SEEN + SHUDDERS])


class TestWhenItIsSaid(_Dying):
    def test_the_body_still_stands_there_and_no_corpse_does(self):
        there = []
        original = self.char2.msg

        def msg(text="", *args, **kwargs):
            line = text[0] if isinstance(text, tuple) else str(text)
            if line.endswith(SINKS):
                there.append((self.char1.location, self.corpses()))
            return original(text, *args, **kwargs)

        with mock.patch.object(self.char2, "msg", side_effect=msg):
            self.char1.at_character_death()
        self.assertEqual(there, [(self.room1, [])])

    def test_a_rest_is_broken_first(self):
        self.char1.traits.fatigue.current = 50
        with mock.patch("world.timed_actions.delay"):
            self.char1.start_resting()
        with heard(self.char2) as seen:
            self.char1.at_character_death()
        self.assertEqual(seen[self.char2][:2], [SEEN + " gets up.", SEEN + SINKS])

    def test_a_fault_in_the_line_stops_no_death(self):
        with mock.patch.object(self.room1, "msg_contents", side_effect=RuntimeError):
            self.char1.at_character_death()
        self.assertEqual(len(self.corpses()), 1)
        self.assertIs(self.char1.location, self.room2)

    def test_a_body_that_is_nowhere_dies_too(self):
        self.char1.location = None
        self.char1.at_character_death()
        self.assertIs(self.char1.location, self.room2)

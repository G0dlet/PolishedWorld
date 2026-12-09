"""
`slay`: every creature's death leaves one line in the activity log, with its
species, who struck and how. Dangerous Rooms, Task DR-T5
(docs/PolishedWorld_Dangerous_Rooms_Decomposition.md §6; Combat Design DR13;
DRD10 (3)).

WHAT EACH TEST PUTS PRESSURE ON
-------------------------------
Each death is driven down its real road: the door (`apply_health_damage`)
with an object as its source, the alarm (`creature_wounds._state_due`, fired
by hand on a DYING rabbit, the clock patched as tests/test_creature_wounds.py
does), and `hunt` (`CmdHunt`, the dice patched to a win). The rabbit is
spawned from its prototype, so its species tag is the prototype's. The words
are the log's contract with the report, so the tests read them as written,
never through `creature_wounds.HOW_*`.

- `TestHow` -- `blow` for the door, `wounds` for the alarm (DRM23); `shot`
  when the door is told so, `blow` when it is told `blow`, and `wounds` for
  the alarm after a shot, PJ12's cost (Projectiles PJ-T1; PJD15).
- `TestTheHunt` -- `hunt`, the hunter as `by`, the species; and red before
  green: a hunted rabbit, and no line.
- `TestBy` -- `[dbref, key]` of the striker: a character's blow; the
  creature itself for a fumble; for the wounds, the striker in the room (and
  the room reads *fells*) and gone from it (and the room reads *dies*, CE9
  unchanged; DRM22); null when the striker has been deleted, which Evennia
  reads back as None, or when no source was kept.
- `TestSpecies` -- the tag's key, not the creature's key (DRM25): a rabbit
  renamed *Thumper* reads `rabbit`; a creature without the tag reads
  `unknown`, the word a `death` line gives the same creature as a killer.
- `TestOneLineWhereItFell` -- one line for one death and none for a second
  call (DRM24); the room is where the creature fell and the actor its own
  dbref, which a line after the delete loses (DRM21); a log that raises does
  not stop the delete; a corpse that raises leaves no line, the reason the
  line stands last before the delete.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_slay_log
"""

from unittest import mock

from evennia.prototypes.spawner import spawn

from commands.hunting_commands import CmdHunt
from tests.test_activity_log import ActivityLogMixin
from tests.test_creature_wounds import KILLED, LOSE, NOW, _AtZero, _rabbit_in
from tests.test_hunt_resolution import ROLL as HUNT_ROLL, _HuntFixture
from evennia.utils.test_resources import EvenniaCommandTest
from typeclasses.characters import _cause_of
from world import creature_wounds as cw


def _pair(obj):
    return [obj.dbref, obj.key]


class _Slain(ActivityLogMixin, _AtZero):
    """`_AtZero`'s clock, die and room lines, with the log in a fresh dir."""

    def slain(self):
        return self.activity_records("slay")

    def the_line(self):
        (entry,) = self.slain()
        return entry

    def struck(self, rabbit, source, **door):
        # 6 on a rabbit of 4 General Hit Points is -2: death outright (CE5).
        rabbit.apply_health_damage(6, location="chest", source=source, **door)

    def dies_of_wounds(self, source=None, leaves=False, deleted=False, how=None):
        """A rabbit at 0 that loses its test, then its alarm; its line."""
        door = {} if how is None else {"how": how}
        rabbit, _ = self._zero(LOSE, source=source, **door)
        self.assertEqual(cw.state_of(rabbit)["kind"], "dying")   # receipt
        self.assertEqual(self.slain(), [])
        if leaves:
            source.move_to(self.room2, quiet=True, move_hooks=False)
        if deleted:
            source.delete()
        self.told.reset_mock()
        self.at(5)
        cw._state_due(rabbit, "dying", NOW + 5)
        self.assertIsNone(rabbit.pk)                              # receipt
        return self.the_line()

    def _zero(self, roll, **kwargs):
        self.roll.return_value = roll
        rabbit = _rabbit_in(self.room1)
        answer = rabbit.apply_health_damage(4, location="chest", **kwargs)
        return rabbit, answer


class TestHow(_Slain):

    def test_a_blow(self):
        self.struck(_rabbit_in(self.room1), self.char1)
        self.assertEqual(self.the_line()["how"], "blow")

    def test_its_wounds(self):
        self.assertEqual(self.dies_of_wounds(source=self.char1)["how"], "wounds")

    def test_a_shot(self):
        # PJ12 (1): a creature that dies at the door of a shot's damage.
        self.struck(_rabbit_in(self.room1), self.char1, how=cw.HOW_SHOT)
        self.assertEqual(self.the_line()["how"], "shot")

    def test_a_blow_told_is_a_blow(self):
        self.struck(_rabbit_in(self.room1), self.char1, how=cw.HOW_BLOW)
        self.assertEqual(self.the_line()["how"], "blow")

    def test_its_wounds_after_a_shot(self):
        # PJ12's cost: shot to 0, it dies of its wounds at the alarm.
        line = self.dies_of_wounds(source=self.char1, how=cw.HOW_SHOT)
        self.assertEqual(line["how"], "wounds")


class TestBy(_Slain):

    def test_a_characters_blow(self):
        self.struck(_rabbit_in(self.room1), self.char1)
        self.assertEqual(self.the_line()["by"], _pair(self.char1))

    def test_a_fumble_names_the_creature_itself(self):
        # `melee._land`'s `source=body`: what dealt the blow is the body.
        rabbit = _rabbit_in(self.room1)
        own = _pair(rabbit)
        self.struck(rabbit, rabbit)
        self.assertEqual(self.the_line()["by"], own)

    def test_the_wounds_with_the_striker_in_the_room(self):
        line = self.dies_of_wounds(source=self.char1)
        self.assertEqual((line["by"], [entry[1:] for entry in self.lines()]),
                         (_pair(self.char1), [(KILLED, self.char1)]))

    def test_the_wounds_with_the_striker_gone(self):
        # DRD10 (3): `by` from the stored source; the room still reads *dies*.
        line = self.dies_of_wounds(source=self.char1, leaves=True)
        self.assertEqual((line["by"], [entry[1:] for entry in self.lines()]),
                         (_pair(self.char1), [("The rabbit dies.", None)]))

    def test_the_wounds_with_the_striker_deleted(self):
        other = _rabbit_in(self.room2)
        line = self.dies_of_wounds(source=other, deleted=True)
        self.assertIsNone(line["by"])
        self.assertIn("by", line)

    def test_the_wounds_with_no_source(self):
        line = self.dies_of_wounds()
        self.assertIsNone(line["by"])
        self.assertIn("by", line)


class TestSpecies(_Slain):

    def test_the_tag_and_not_the_key(self):
        rabbit = _rabbit_in(self.room1)
        rabbit.key = "Thumper"
        self.struck(rabbit, self.char1)
        line = self.the_line()
        self.assertEqual((line["actor"][1], line["species"]), ("Thumper", "rabbit"))

    def test_a_creature_without_the_tag_is_unknown_on_both_lines(self):
        beast = _rabbit_in(self.room1)
        beast.tags.remove("rabbit", category="creature")
        beast.key = "beast"
        self.assertEqual(_cause_of(beast, self.char1), "unknown")   # `death`'s word
        self.struck(beast, self.char1)
        self.assertEqual(self.the_line()["species"], "unknown")


class TestOneLineWhereItFell(_Slain):

    def test_one_line_and_its_fields(self):
        rabbit = _rabbit_in(self.room1)
        own = _pair(rabbit)
        self.struck(rabbit, self.char1)
        line = self.the_line()
        self.assertEqual(
            {key: line[key] for key in ("actor", "room", "species", "by", "how")},
            {"actor": own, "room": self.room1.dbref, "species": "rabbit",
             "by": _pair(self.char1), "how": "blow"},
        )

    def test_a_second_call_writes_nothing(self):
        rabbit = _rabbit_in(self.room1)
        self.struck(rabbit, self.char1)
        rabbit.at_death(self.char1, how=cw.HOW_BLOW)
        self.assertEqual(len(self.slain()), 1)

    def test_a_log_that_raises_does_not_stop_the_death(self):
        rabbit = _rabbit_in(self.room1)
        with mock.patch("world.activity_log.record", side_effect=ValueError("boom")), \
                mock.patch("typeclasses.creatures.logger") as logger:
            self.struck(rabbit, self.char1)
        self.assertIsNone(rabbit.pk)
        self.assertEqual(
            [o.key for o in self.room1.contents if o.key == "rabbit corpse"],
            ["rabbit corpse"])
        logger.log_trace.assert_called_once()

    def test_a_corpse_that_raises_leaves_no_line(self):
        # Val 5: the line is true exactly when the delete happens.
        rabbit = _rabbit_in(self.room1)
        with mock.patch("typeclasses.creatures.create_object",
                        side_effect=RuntimeError("no corpse")):
            with self.assertRaises(RuntimeError):
                self.struck(rabbit, self.char1)
        self.assertTrue(rabbit.pk)
        self.assertEqual(self.slain(), [])


class TestTheHunt(ActivityLogMixin, _HuntFixture, EvenniaCommandTest):
    """`hunt rabbit` won: the dice give the hunter 10 and the rabbit 90."""

    def test_a_hunted_rabbit_leaves_one_line(self):
        rabbit = spawn("rabbit")[0]
        rabbit.move_to(self.room1, quiet=True, move_hooks=False)
        rabbit.db.flee_skill = 30
        own = _pair(rabbit)
        trait = self.char1.skills.get("hunting")
        trait.mod = 50 - trait.current
        with mock.patch(HUNT_ROLL, side_effect=[10, 90]):
            self.call(CmdHunt(), "rabbit", caller=self.char1)
        self.assertIsNone(rabbit.pk)                              # receipt: caught
        (line,) = self.activity_records("slay")
        self.assertEqual(
            {key: line[key] for key in ("actor", "room", "species", "by", "how")},
            {"actor": own, "room": self.room1.dbref, "species": "rabbit",
             "by": _pair(self.char1), "how": "hunt"},
        )

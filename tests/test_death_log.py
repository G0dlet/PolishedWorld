"""
`death`: every death of a character leaves one line in the activity log, with
its cause and its room. Dangerous Rooms, Task DR-T4
(docs/PolishedWorld_Dangerous_Rooms_Decomposition.md §6; Combat Design DR13;
DRD10 (1), (2)).

WHAT EACH TEST PUTS PRESSURE ON
-------------------------------
Each death is driven down its real road: the survival tick
(`survival_ticker._deplete_character`, the weather patched out), the door
(`apply_health_damage`) with an object as its source, and a wound's clock
(`wounds._clock_due`, fired by hand with `world.wounds._now` patched, as
tests/test_wound_clocks.py does). The creature is a rabbit spawned from its
prototype, so its species tag is the prototype's; the wolf comes at DR-T12.

- `TestTheCause` -- the line's `cause`: `thirst`, `hunger`, `hunger+thirst`
  read from the gauges at their floor under `"survival"` (DRM16); a species'
  key for a creature's blow, `character` for a character's; and the reader's
  edges, `unknown` for no killer, a string read as itself, `survival` when no
  gauge stands at its floor. A line that is not `blood` has no `after`. A
  body's own shot, its *Misfire*, reads `character` and the line has no
  `how`: the door takes the word and writes nothing of it, whatever the
  word (Projectiles PJ-T1's STOPP 0; OQ-PJ7, PJD15).
- `TestBlood` -- a death by the clock is `blood`, and `after` is always there:
  the rabbit that made the wound, or None when no source is kept (DRM17).
- `TestOneLineWhereItFell` -- one line for one death, none for a second call
  while the guard stands (DRM19); the room is where the body fell, not where
  it comes back (DRM15); a log that raises does not stop the death.
- `TestTheSource` -- `wound_source`: written by the door as the cause's
  string, never the object (DRM20; the line alone cannot tell, since the log
  writes an object as its `str()`, which is its key); `"survival"` leaves it;
  `heal` and `mend` remove it when no damage is left and keep it while some
  is; a death removes it (DRM18).

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_death_log
"""

from unittest import mock

from evennia.prototypes.spawner import spawn

from tests.test_activity_log import ActivityLogMixin
from tests.test_wound_clocks import NOW, _Clock
from tests.test_wound_states import MADE, ROLL, WIN
from world import survival_ticker, wounds

WEATHER = "world.survival_ticker.apply_thermal_stress"
SOURCE = "wound_source"


class _Deaths(ActivityLogMixin, _Clock):
    """
    char1 in room1, respawning in room2 (the clock fixture's), Glancing Blow
    off, the wound clock and its alarm patched; a rabbit in room1.
    """

    def setUp(self):
        super().setUp()
        self.rabbit = spawn("rabbit")[0]
        self.rabbit.location = self.room1
        self.hunger = self.char1.traits.hunger
        self.thirst = self.char1.traits.thirst

    def deaths(self):
        return self.activity_records("death")

    def the_death(self):
        (entry,) = self.deaths()
        return entry

    def one_from_death(self):
        # The fixture's head is 4: a Major Wound at 8, and 7 on every
        # location leaves the head one point short of it.
        self.char1.apply_health_damage(7, location=wounds.ALL)
        self.assertEqual(self.deaths(), [])   # receipt: the body lives

    def tick(self):
        with mock.patch(WEATHER):
            survival_ticker._deplete_character(self.char1)

    def hit(self, amount, location, source, roll=WIN, **door):
        """The door, with an object as the source and the die fixed."""
        with mock.patch(ROLL, return_value=roll), mock.patch.object(self.char1, "msg"):
            return self.char1.apply_health_damage(
                amount, location=location, source=source,
                made=None if location == wounds.ALL else MADE, **door)


class TestTheCause(_Deaths):
    def test_a_death_of_thirst_reads_thirst(self):
        self.one_from_death()
        self.thirst.current = self.thirst.min
        self.char1.db.starve_progress = survival_ticker.STARVE_TICKS_PER_POINT - 1
        self.tick()
        entry = self.the_death()
        self.assertEqual(entry["cause"], "thirst")
        self.assertNotIn("after", entry)

    def test_a_death_of_hunger_reads_hunger(self):
        self.one_from_death()
        self.hunger.current = self.hunger.min
        self.char1.db.starve_progress = survival_ticker.STARVE_TICKS_PER_POINT - 1
        self.tick()
        self.assertEqual(self.the_death()["cause"], "hunger")

    def test_a_death_of_both_reads_hunger_then_thirst(self):
        self.one_from_death()
        self.hunger.current = self.hunger.min
        self.thirst.current = self.thirst.min
        self.tick()
        self.assertEqual(self.the_death()["cause"], "hunger+thirst")

    def test_a_creatures_blow_reads_its_species(self):
        self.hit(8, wounds.ALL, self.rabbit)
        entry = self.the_death()
        self.assertEqual(entry["cause"], "rabbit")
        self.assertNotIn("after", entry)

    def test_a_characters_blow_reads_character(self):
        self.hit(8, wounds.ALL, self.char2)
        self.assertEqual(self.the_death()["cause"], "character")

    def test_a_misfire_reads_character_and_writes_no_how(self):
        # OQ-PJ7: the one shot that can kill a character is its own, and
        # the line reads as a fumbled blow on oneself does (`melee._land`).
        self.hit(8, wounds.ALL, self.char1, how="shot")
        entry = self.the_death()
        self.assertEqual((entry["cause"], "how" in entry), ("character", False))

    def test_a_word_the_door_does_not_know_is_taken_and_not_written(self):
        # The character imports none of the creature's words (PJD15).
        self.hit(8, wounds.ALL, self.char2, how="shoot")
        entry = self.the_death()
        self.assertEqual((entry["cause"], "how" in entry), ("character", False))

    def test_no_killer_reads_unknown(self):
        self.char1.at_character_death()
        self.assertEqual(self.the_death()["cause"], "unknown")

    def test_a_string_it_does_not_know_is_read_as_itself(self):
        self.char1.at_character_death(killer="fall")
        self.assertEqual(self.the_death()["cause"], "fall")

    def test_survival_with_no_gauge_at_its_floor_reads_survival(self):
        self.char1.at_character_death(killer="survival")
        self.assertEqual(self.the_death()["cause"], "survival")


class TestBlood(_Deaths):
    def test_the_clock_after_a_rabbits_blow_is_blood_after_the_rabbit(self):
        self.hit(6, "left_arm", self.rabbit)   # arm 3: -3, Major; won, a clock
        self.assertEqual(self.clocks(), {"left_arm": NOW + 1260})   # receipt
        self.at(1260)
        with mock.patch.object(self.char1, "msg"):
            wounds._clock_due(self.char1, "left_arm", NOW + 1260)
        entry = self.the_death()
        self.assertEqual((entry["cause"], entry["after"]), ("blood", "rabbit"))

    def test_the_clock_with_no_source_is_blood_after_nothing(self):
        self.blow(6, "left_arm")   # the fixture's blow: no source
        self.at(1260)
        with mock.patch.object(self.char1, "msg"):
            wounds._clock_due(self.char1, "left_arm", NOW + 1260)
        entry = self.the_death()
        self.assertEqual(entry["cause"], "blood")
        self.assertIn("after", entry)
        self.assertIsNone(entry["after"])


class TestOneLineWhereItFell(_Deaths):
    def test_one_death_writes_one_line_and_a_second_call_none(self):
        self.char1.ndb._dying = True
        self.char1.at_character_death(killer="survival")
        self.assertEqual(self.deaths(), [])
        self.char1.ndb._dying = False
        self.char1.at_character_death(killer="survival")
        self.assertEqual(len(self.deaths()), 1)

    def test_the_room_is_where_the_body_fell(self):
        self.hit(8, wounds.ALL, self.rabbit)
        self.assertEqual(self.char1.location, self.room2)   # receipt: it came back
        entry = self.the_death()
        self.assertEqual(entry["room"], self.room1.dbref)
        self.assertEqual(entry["actor"], [self.char1.dbref, self.char1.key])

    def test_a_log_that_raises_does_not_stop_the_death(self):
        with mock.patch("typeclasses.characters.activity_log.record",
                        side_effect=RuntimeError("disk")), \
                mock.patch("typeclasses.characters.logger.log_trace") as trace:
            self.hit(8, wounds.ALL, self.rabbit)
        trace.assert_called()
        self.assertEqual(self.char1.location, self.room2)
        self.assertFalse(self.char1.attributes.has("body_damage"))


class TestTheSource(_Deaths):
    def stored(self):
        return self.char1.attributes.get(SOURCE)

    def test_the_door_stores_the_species_key_and_not_the_creature(self):
        self.hit(2, "left_arm", self.rabbit)
        self.assertEqual(self.stored(), "rabbit")
        self.assertIs(type(self.stored()), str)

    def test_the_door_stores_character_for_a_character(self):
        self.hit(2, "left_arm", self.char2)
        self.assertEqual(self.stored(), "character")

    def test_survival_leaves_the_source(self):
        self.hit(2, "left_arm", self.rabbit)
        self.char1.apply_health_damage(1, location=wounds.ALL, source="survival")
        self.assertEqual(self.stored(), "rabbit")

    def test_heal_that_leaves_no_damage_removes_it_and_one_that_leaves_some_keeps_it(self):
        self.hit(2, "left_arm", self.rabbit)
        self.assertEqual(wounds.heal(self.char1, 1), 1)
        self.assertEqual(self.stored(), "rabbit")
        self.assertEqual(wounds.heal(self.char1, 5), 1)
        self.assertFalse(self.char1.attributes.has(SOURCE))

    def test_mend_that_leaves_no_damage_removes_it(self):
        self.hit(2, "left_arm", self.rabbit)
        self.assertEqual(wounds.mend(self.char1, "left_arm", 1), 1)
        self.assertEqual(self.stored(), "rabbit")
        self.assertEqual(wounds.mend(self.char1, "left_arm", 5), 1)
        self.assertFalse(self.char1.attributes.has(SOURCE))

    def test_a_death_removes_it(self):
        self.hit(2, "left_arm", self.rabbit)
        self.char1.at_character_death(killer="wound")
        self.assertEqual(self.the_death()["after"], "rabbit")
        self.assertFalse(self.char1.attributes.has(SOURCE))

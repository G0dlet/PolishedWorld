"""
Meat is as old as its body (Food Decomposition FO-T4; FOD3, Cooking E3).

`harvest` reads the body's age on the decay clock once (`Corpse.age_hours`)
and starts every `Food` it spawns with it, before the move to the hands; a
hide or a bone is no food and gets no record. The gate lets soft parts
through while the body is no worse than *stale*, under 48 hours, and raw
meat is off from 48, so meat is never born off.

The game's clock is pinned as `tests/test_decay.py` pins it (room1, a summer
field, is where the body lies and the hunter stands); the roll is pinned at
the command's own `skill_check`, as `tests/test_harvest_guard.py` pins it.

- TestTheBodyReadsItsAge -- the public reader.
- TestMeatIsAsOldAsItsBody -- 0, 30 and 47 hours: fresh, turning, and an
  hour from off (FOM14: `used` dropped; FOM15: the age read from
  `death_time`, which the body's clock no longer is).
- TestHideAndBone -- no record on what is no food (FOM16, STOPP 0 point 2:
  every part started).
- TestACritical -- every portion of a critical carries the age.
- TestPastTheCeiling -- meat set down at the hunter's feet carries it too,
  and reads the floor's place.
"""

from unittest import mock

from evennia import create_object
from evennia.utils.test_resources import EvenniaCommandTest

from commands.hunting_commands import CmdHarvest
from tests.test_activity_log import ActivityLogMixin
from tests.test_decay import RecordMixin
from tests.test_set_down import CEILING, _CeilingFixture
from typeclasses.consumables import Food
from world import decay
from world.skillcheck import CRITICAL, SUCCESS

CHARACTER = "typeclasses.characters.Character"
CORPSE = "typeclasses.corpse.Corpse"


class HarvestMixin(ActivityLogMixin, RecordMixin):
    character_typeclass = CHARACTER

    def setUp(self):
        super().setUp()
        self.char1.location = self.field

    def body(self, hours):
        corpse = create_object(CORPSE, key="carcass", location=self.field)
        if hours:
            decay.age_by(corpse, hours)
        self.assertAlmostEqual(decay.age(corpse), float(hours))   # a receipt
        return corpse

    def harvest(self, part, result=SUCCESS):
        outcome = {"success": True, "result": result, "crit_score": 0}
        self.char1.cooldowns.clear()
        before = set(self.char1.contents) | set(self.field.contents)
        with mock.patch("commands.hunting_commands.skill_check", return_value=outcome):
            self.call(CmdHarvest(), f"{part} from carcass", caller=self.char1)
        taken = (set(self.char1.contents) | set(self.field.contents)) - before
        self.assertTrue(taken)    # a receipt: the success branch spawned
        return sorted(taken, key=lambda obj: obj.id)


class TestTheBodyReadsItsAge(HarvestMixin, EvenniaCommandTest):
    def test_age_hours_is_the_clocks(self):
        corpse = self.body(30)
        self.assertAlmostEqual(corpse.age_hours, decay.age(corpse))


class TestMeatIsAsOldAsItsBody(HarvestMixin, EvenniaCommandTest):
    def meat_from(self, hours):
        meats = self.harvest("meat", result=SUCCESS)
        for meat in meats:
            self.assertIsInstance(meat, Food)
            self.assertAlmostEqual(meat.age_hours, float(hours))
        return meats

    def test_a_fresh_body_gives_fresh_meat(self):
        self.body(0)
        for meat in self.meat_from(0):
            self.assertEqual(meat.stage, Food.FRESH)

    def test_a_body_of_thirty_hours_gives_turning_meat(self):
        self.body(30)
        for meat in self.meat_from(30):
            self.assertEqual(meat.stage, Food.TURNING)

    def test_a_body_of_forty_seven_hours_gives_meat_an_hour_from_off(self):
        self.body(47)
        for meat in self.meat_from(47):
            self.assertEqual(meat.stage, Food.TURNING)
            decay.age_by(meat, 1)
            self.assertEqual(meat.stage, Food.OFF)


class TestHideAndBone(HarvestMixin, EvenniaCommandTest):
    def test_no_record_on_what_is_no_food(self):
        self.body(30)
        for part in ("hide", "bone"):
            with self.subTest(part=part):
                for obj in self.harvest(part):
                    self.assertNotIsInstance(obj, Food)
                    self.assertFalse(obj.attributes.has(decay.RECORD_ATTR))


class TestACritical(HarvestMixin, EvenniaCommandTest):
    def test_every_portion_carries_the_age(self):
        self.body(30)
        meats = self.harvest("meat", result=CRITICAL)
        self.assertGreater(len(meats), 2)    # a receipt: more than a success's 2
        for meat in meats:
            self.assertAlmostEqual(meat.age_hours, 30.0)


class TestPastTheCeiling(_CeilingFixture, HarvestMixin, EvenniaCommandTest):
    def test_meat_set_down_carries_the_age(self):
        self.load_to(CEILING, zeros=19)
        self.body(30)
        meats = self.harvest("meat")
        self.assertTrue(meats)
        for meat in meats:
            self.assertEqual(meat.location, self.field)
            self.assertAlmostEqual(meat.age_hours, 30.0)
            self.assertEqual(meat.db.decay["counter"], decay.EXPOSED)

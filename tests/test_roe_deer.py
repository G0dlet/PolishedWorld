"""
The roe deer, its template and its venison (Roe Deer Decomposition RD-T1;
RDD2; Forest Species Design FA5-FA7).

The deer's numbers are the project's own where the book's deer is a stag
(Monsters of Legend p. 109): SIZ 8, CON 11, 1 Armour Point, Evade 70 %,
3 Combat Actions, Strike Rank +13, `flee_skill` 50 written in the
prototype (FA6), no temper. It has a template of its own with the wolf's
divisors (FA7) and a meat of its own, `deer_meat`, *raw venison* (RDD2).

- **TestTheRoeDeer** -- a spawned deer's fields, read through the names the
  fight, the turn and the hunt ask, as a table cell by cell: a number that
  drifts fails by its name, and every wrong cell is listed at once (no
  subTest, Testing Reference §28.1; the failures are collected). 10 General
  Hit Points, a rating of 5 and Resilience 43 by CE4 and CE7, worked out and
  never stored. Presses on a field left out of the prototype, which falls
  silently to the typeclass's default -- `flee_skill` to 30 (RDM1), `siz`
  to 8 by luck, `harvest_template` to the rabbit's. The value is what is
  asserted, not the attribute's presence: `flee_skill` is an
  `AttributeProperty` with autocreate, so the class writes its 30 at
  creation and `attributes.has` is true either way.
- **TestItIsHuntedNotFought** -- `hunt roe deer` is not refused (no
  temper), and the opposed check reads the deer's 50 (the call spied, as
  tests/test_hunt_resolution.py spies it). Won, the body is *roe deer
  corpse* with `creature_type` `roe_deer` and SIZ 8. Presses on the
  prototype's `flee_skill` lost (RDM1: the hunt rolls against 30) and on a
  temper copied from the wolf's row (the hunt would refuse).
- **TestItsBody** -- the deer killed through its door, 15 on 10 General Hit
  Points being minus its rating, with the wound dice made to raise, since
  that death takes no roll; each part harvested through `harvest`
  with the check pinned to a plain success: four `deer_meat`, two
  `raw_hide`, two `bone`. Presses on the wolf's template named (RDM2: the
  meat is `wolf_meat`), on SIZ 10 (RDM3: five, three, two) and on a meat
  divisor of 4 (RDM4: two portions).
- **TestItsVenison** -- `eat venison` restores 15 and deletes the portion;
  beside a rabbit's meat `venison` names the deer's alone, and `look deer`
  finds the animal while the hunter carries *raw venison*, whose alias
  *deer meat* lies close. Presses on an alias list that drops *venison* or
  adds *deer*.

Red before green: against `6ba578f` there is no prototype `roe_deer`, and
`spawn("roe_deer")` raises; every test that spawns errors.

    evennia test --settings settings.py tests.test_roe_deer
"""

from unittest import mock

from evennia.prototypes.prototypes import search_prototype
from evennia.prototypes.spawner import spawn
from evennia.utils.test_resources import EvenniaCommandTest, EvenniaTest
from evennia.utils.utils import inherits_from

from commands.consumption_commands import CmdEat
from commands.hunting_commands import CmdHarvest, CmdHunt
from commands.world_commands import CmdRoomLook
from tests.test_activity_log import ActivityLogMixin
from typeclasses.corpse import Corpse
from world import creature_wounds as cw
from world.skillcheck import SUCCESS, opposed_check

CHARACTER = "typeclasses.characters.Character"
ROOM = "typeclasses.rooms.Room"
ROLL = "world.skillcheck.randint"
OPPOSED = "commands.hunting_commands.opposed_check"
CHECK = "commands.hunting_commands.skill_check"
WOUND_CHECK = "world.creature_wounds.skill_check"
WOUND_ROLL = "world.creature_wounds.randint"


def _deer_in(room):
    """A roe deer spawned from its prototype, standing in `room`."""
    deer = spawn("roe_deer")[0]
    deer.move_to(room, quiet=True, move_hooks=False)
    return deer


def _corpses_in(room):
    return [obj for obj in room.contents if inherits_from(obj, Corpse)]


def _carried(character, prototype_key):
    """How many objects of `prototype_key` the character holds."""
    return sum(
        1 for obj in character.contents
        if obj.tags.has(prototype_key, category="from_prototype")
    )


class TestTheRoeDeer(EvenniaTest):
    """FA5's and FA6's fields, as the fight, the turn and the hunt read them."""

    def setUp(self):
        super().setUp()
        self.deer = _deer_in(self.room1)

    def test_the_fields_cell_by_cell(self):
        deer = self.deer
        table = (
            ("key", deer.key, "roe deer"),
            ("siz", deer.siz, 8),
            ("con", deer.con, 11),
            ("armour points", cw.armour_points_of(deer), 1),
            ("evade", deer.evade_value(), 70),
            ("combat actions", deer.combat_actions_max(), 3),
            ("strike rank", deer.strike_rank_value(), 13),
            ("flee_skill", deer.flee_skill, 50),
            ("harvest_template", deer.harvest_template, "roe_deer"),
            ("temper", deer.has_temper(), False),
            ("natural_weapons", deer.natural_weapons, None),
        )
        wrong = [(name, got, meant) for name, got, meant in table if got != meant]
        self.assertEqual(wrong, [], "cells that drifted: (field, got, meant)")

    def test_its_alias_and_species(self):
        self.assertIn("deer", self.deer.aliases.all())
        self.assertTrue(self.deer.tags.has("roe_deer", category="creature"))

    def test_its_figures_by_ce4_and_ce7(self):
        self.assertEqual(
            (cw.general_hit_points_of(self.deer), cw.critical_rating_of(self.deer),
             cw.resilience_of(self.deer)),
            (10, 5, 43),
        )

    def test_resilience_is_worked_out_not_stored(self):
        self.assertFalse(self.deer.attributes.has("resilience"))


class _HunterFixture:
    character_typeclass = CHARACTER
    room_typeclass = ROOM

    def setUp(self):
        super().setUp()
        self.char1.cooldowns.clear()
        # Fresh: the fatigue term of physical_modifier() is 0 (S3.2).
        self.char1.traits.fatigue.current = 100
        self.deer = _deer_in(self.room1)

    def set_hunting(self, value):
        trait = self.char1.skills.get("hunting")
        trait.mod = value - trait.current   # counter: value = current + mod
        self.assertEqual(self.char1.physical_modifier(), 0)
        self.assertEqual(trait.value, value)


class TestItIsHuntedNotFought(ActivityLogMixin, _HunterFixture, EvenniaCommandTest):
    """`hunt` takes the deer as quarry and rolls against its 50 (FA6)."""

    def test_the_hunt_rolls_against_fifty(self):
        self.set_hunting(30)
        # The hunter fails at 30 with 90; the deer succeeds at 50 with 10.
        with mock.patch(OPPOSED, wraps=opposed_check) as spy, \
                mock.patch(ROLL, side_effect=[90, 10]):
            line = self.call(CmdHunt(), "roe deer", caller=self.char1)
        spy.assert_called_once()
        args, kwargs = spy.call_args
        self.assertEqual(args, (30, 50))
        self.assertEqual(kwargs.get("attacker_mod", 0), 0)
        self.assertNotIn("no quarry", line)
        self.assertIn("bolts", line)
        self.assertEqual(_corpses_in(self.room1), [])

    def test_a_won_hunt_leaves_a_roe_deer_corpse(self):
        self.set_hunting(50)
        with mock.patch(ROLL, side_effect=[5, 95]):
            line = self.call(CmdHunt(), "deer", caller=self.char1)
        self.assertIn("You fell the roe deer.", line)
        self.assertIsNone(self.deer.pk)
        corpses = _corpses_in(self.room1)
        self.assertEqual([c.key for c in corpses], ["roe deer corpse"])
        self.assertEqual(
            (corpses[0].db.creature_type, corpses[0].db.creature_siz),
            ("roe_deer", 8),
        )


class TestItsBody(_HunterFixture, EvenniaCommandTest):
    """The deer killed through its door, and its three parts through `harvest`."""

    def setUp(self):
        super().setUp()
        # 15 on 10 is minus the rating of 5: death outright, with no roll
        # (CE5). The dice raise, so a body that would live or die by the
        # Resilience test or the Critical Wound table -- a SIZ that moved --
        # fails here every time, not one run in two.
        with mock.patch(WOUND_CHECK, side_effect=AssertionError("rolled")), \
                mock.patch(WOUND_ROLL, side_effect=AssertionError("rolled")):
            answer = self.deer.apply_health_damage(
                15, location="chest", source=self.char1)
        self.assertTrue(answer["dies"])                           # receipt
        corpses = _corpses_in(self.room1)
        self.assertEqual(len(corpses), 1)
        self.corpse = corpses[0]
        self.assertEqual(self.corpse.key, "roe deer corpse")

    def harvest(self, part):
        self.char1.cooldowns.clear()
        with mock.patch(CHECK, return_value={"success": True, "result": SUCCESS}):
            return self.call(
                CmdHarvest(), f"{part} from roe deer corpse", caller=self.char1)

    def test_the_listing_names_three_parts(self):
        said = self.call(CmdHarvest(), "roe deer corpse", caller=self.char1)
        for part in ("meat", "hide", "bone"):
            self.assertIn(part, said)

    def test_meat_hide_and_bone_at_siz_eight(self):
        said = {part: self.harvest(part) for part in ("meat", "hide", "bone")}
        got = {key: _carried(self.char1, key)
               for key in ("deer_meat", "raw_hide", "bone", "wolf_meat")}
        self.assertEqual(
            got, {"deer_meat": 4, "raw_hide": 2, "bone": 2, "wolf_meat": 0}, said)
        self.assertEqual(
            self.corpse.db.harvested, {"meat": True, "hide": True, "bone": True})


class TestItsVenison(_HunterFixture, EvenniaCommandTest):
    """`eat venison`, and the words that name it beside other meat."""

    def carry(self, prototype_key):
        obj = spawn(prototype_key)[0]
        obj.move_to(self.char1, quiet=True, move_hooks=False)
        return obj

    def test_venison_is_eaten(self):
        venison = self.carry("deer_meat")
        hunger = self.char1.traits.hunger
        hunger.current = 50
        said = self.call(CmdEat(), "venison", "You eat ", caller=self.char1)
        self.assertIn("Lean and chewy raw", said)
        self.assertEqual(hunger.current, 65)
        self.assertNotIn(venison, self.char1.contents)
        self.assertEqual(search_prototype(key="deer_meat", no_db=True)[0]["key"],
                         "raw venison")

    def test_venison_names_the_deers_meat_alone(self):
        rabbit = self.carry("rabbit_meat")
        venison = self.carry("deer_meat")
        self.char1.traits.hunger.current = 50
        said = self.call(CmdEat(), "venison", "You eat ", caller=self.char1)
        self.assertIn("raw venison", said)
        self.assertNotIn(venison, self.char1.contents)
        self.assertIn(rabbit, self.char1.contents)

    def test_look_deer_finds_the_animal_beside_venison(self):
        self.carry("deer_meat")
        said = self.call(CmdRoomLook(), "deer", caller=self.char1)
        self.assertIn("slight roe deer", said)
        self.assertNotIn("raw venison", said)

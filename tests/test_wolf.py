"""
The wolf, its template and its meat (Dangerous Rooms Decomposition DR-T12;
Combat Design DR8 (1), (6); DRD4, DRD9).

The wolf's prototype is the book's row whole (Monsters of Legend p. 122):
CON 14, SIZ 10, 2 Armour Points, Evade 55 %, 2 Combat Actions, Strike
Rank +12, Athletics 80 %, a bite at 60 % for 1D8 and a claw at 30 % for
1D3, both size M; a temper, the leap, and tactics *aggressive*.

- **TestTheWolf** -- a spawned wolf's figures, read through the names the
  fight and the turn ask (MLD8): the row; `tactics_of` *aggressive*, the
  word in the prototype (DRM49); `fighting_with` the bite (DRM50); 12
  General Hit Points, a rating of 6 and Resilience 52 by CE4 and CE7, the
  last worked out and never stored (DRM53: a stored 52 reads the same, so
  the row's absence is what is asserted).
- **TestItsBody** -- the wolf killed through its door, 18 on 12 General Hit
  Points being minus its rating, death outright (CE5); its corpse yields,
  at the SIZ the corpse carries, five of `wolf_meat`, three `raw_hide` and
  two `bone` (DRD9; DRM51 the hide a new prototype, DRM52 the rabbit's SIZ).
- **TestItsMeat** -- `eat wolf meat`: 15 to hunger, the portion gone.
- **TestTheCensus** -- every creature prototype in world/prototypes.py,
  read as tests/test_creature_wounds.py's census reads them: one with a
  temper and two Combat Actions or fewer is not *guarded* (DRD4), since
  *guarded* asks for a full pool before a blow and a body being struck
  has none. A wolf planted in the module without the word is named; the
  census is held to the wolf, so it cannot pass by finding nothing. No
  subTest (Testing Reference §28.1); the failures are collected.

Red before green: against `8f81285` there is no prototype `wolf`, and
`spawn("wolf")` raises; every test that spawns errors, and the census does
not find the wolf.

    evennia test --settings settings.py tests.test_wolf
"""

from unittest import mock

from evennia.prototypes.prototypes import search_prototype
from evennia.prototypes.spawner import spawn
from evennia.utils.test_resources import (
    EvenniaCommandTest, EvenniaTest, EvenniaTestCase)
from evennia.utils.utils import inherits_from

from commands.consumption_commands import CmdEat
from tests.test_creature_wounds import _creature_prototypes
from typeclasses.corpse import Corpse
from world import creature_wounds as cw
from world import melee
from world import prototypes as world_prototypes
from world.harvest_templates import compute_yield, get_template


def _wolf_in(room):
    """A wolf spawned from its prototype, standing in `room`."""
    wolf = spawn("wolf")[0]
    wolf.move_to(room, quiet=True, move_hooks=False)
    return wolf


def _guarded():
    """Creature prototypes with a temper and a small pool, not aggressive."""
    return [
        proto["prototype_key"]
        for proto in _creature_prototypes()
        if proto.get("temper")
        and (proto.get("combat_actions") or 0) <= 2
        and proto.get("tactics") != melee.AGGRESSIVE
    ]


class TestTheWolf(EvenniaTest):
    """The book's row, as the fight and the turn read it."""

    def setUp(self):
        super().setUp()
        self.wolf = _wolf_in(self.room1)

    def test_the_books_row(self):
        wolf = self.wolf
        self.assertEqual(
            (wolf.siz, wolf.con, cw.armour_points_of(wolf), wolf.evade_value(),
             wolf.combat_actions_max(), wolf.strike_rank_value(),
             wolf.athletics, wolf.has_temper(), wolf.leaps),
            (10, 14, 2, 55, 2, 12, 80, True, True),
        )

    def test_its_species_and_template(self):
        self.assertTrue(self.wolf.tags.has("wolf", category="creature"))
        self.assertEqual(self.wolf.harvest_template, "wolf")

    def test_its_tactics_are_aggressive(self):
        # DRM49: the word left out is *guarded*, the default (DRD4).
        self.assertEqual(melee.tactics_of(self.wolf), melee.AGGRESSIVE)

    def test_it_strikes_with_its_bite(self):
        # DRM50: the claw's skill above the bite's.
        row = self.wolf.fighting_with().main
        self.assertEqual(
            (row["skill"], row["damage"], row["size"], row["verb"], row["noun"]),
            (60, "1D8", "M", "bite", "bite"),
        )
        self.assertEqual(self.wolf.natural_weapons["claw"],
                         {"skill": 30, "damage": "1D3", "size": "M"})

    def test_its_figures_by_ce4_and_ce7(self):
        self.assertEqual(
            (cw.general_hit_points_of(self.wolf), cw.critical_rating_of(self.wolf),
             cw.resilience_of(self.wolf)),
            (12, 6, 52),
        )

    def test_resilience_is_worked_out_not_stored(self):
        # DRM53: the book prints the formula's figure, so nothing is stored.
        self.assertFalse(self.wolf.attributes.has("resilience"))


class TestItsBody(EvenniaTest):
    """The wolf killed through its door, and what its corpse gives."""

    def test_the_corpse_yields_at_siz_ten(self):
        wolf = _wolf_in(self.room1)
        answer = wolf.apply_health_damage(18, location="chest", source=self.char1)
        self.assertTrue(answer["dies"])                           # receipt
        corpses = [obj for obj in self.room1.contents if inherits_from(obj, Corpse)]
        self.assertEqual(len(corpses), 1)
        corpse = corpses[0]
        parts = get_template(corpse.db.creature_type)
        got = {part["prototype"]: compute_yield(part, corpse.db.creature_siz)
               for part in parts.values()}
        self.assertEqual(got, {"wolf_meat": 5, "raw_hide": 3, "bone": 2})
        for key in got:
            self.assertEqual(len(search_prototype(key=key, no_db=True)), 1, key)


class TestItsMeat(EvenniaCommandTest):
    """`eat wolf meat` restores 15 and the portion is gone."""

    character_typeclass = "typeclasses.characters.Character"

    def test_wolf_meat_is_eaten(self):
        meat = spawn("wolf_meat")[0]
        meat.move_to(self.char1, quiet=True, move_hooks=False)
        hunger = self.char1.traits.hunger
        hunger.current = 50
        said = self.call(CmdEat(), "wolf meat", "You eat ", caller=self.char1)
        self.assertIn("Rank and stringy raw", said)
        self.assertEqual(hunger.current, 65)
        self.assertNotIn(meat, self.char1.contents)
        self.assertEqual(search_prototype(key="wolf_meat", no_db=True)[0]["key"],
                         "raw wolf meat")


class TestTheCensus(EvenniaTestCase):
    """A species with a temper and a small pool is not *guarded* (DRD4)."""

    def test_the_census_reads_the_wolf(self):
        keys = {proto["prototype_key"] for proto in _creature_prototypes()}
        self.assertIn("wolf", keys)

    def test_no_species_with_a_temper_stands_guarded(self):
        self.assertEqual(
            _guarded(), [],
            "a creature prototype with a temper and two Combat Actions or "
            "fewer must set `tactics` to *aggressive* (Dangerous Rooms DRD4): "
            "*guarded* asks for a full pool, and a body being struck has none")

    def test_a_planted_guarded_wolf_is_named(self):
        planted = {key: value for key, value in world_prototypes.WOLF.items()
                   if key != "tactics"}
        planted["prototype_key"] = "guarded_wolf"
        with mock.patch.object(world_prototypes, "GUARDED_WOLF", planted, create=True):
            self.assertEqual(_guarded(), ["guarded_wolf"])

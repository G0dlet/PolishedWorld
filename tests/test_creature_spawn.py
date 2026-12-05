"""
Unit tests for `CreatureSpawnScript`'s home and count (Dangerous Rooms DR-T2;
Combat Design DR7 (4), (5); closes OQ-HV2 in code).

A spawned creature's home is the room it was spawned in, and the script counts
a room's creatures by home -- the species tag and `db_home`, one query per
room and species -- wherever they stand. A creature whose home is Limbo or
nothing is no room's; one that lies OUT or DYING is still there and counted;
a dead one has been deleted by `at_death` and is in no query.

WHAT EACH CLASS PRESSURES
-------------------------
1. TestTheSpawnGivesAHome    -- `_spawn_one` sets `home` with `location`
   (DRM8: the home left at `DEFAULT_HOME`).
2. TestARoomCountsByHome     -- the count by home and species: a room whose
   rabbit stands elsewhere is not filled (DRM7, the count by presence); one
   whose rabbit died is; a creature at home in Limbo or nowhere is not
   counted; another species is not counted as this one (DRM9); a rabbit
   that lies OUT or DYING is counted (DRM10, a count that reads the state).
3. TestEverySpeciesCarriesItsTag -- every creature prototype carries its own
   key as a tag in the category `creature`, the tag the count reads.

Red before green (DR-T2): against `47b43b6` a spawned rabbit's home is not the
room, and a room whose rabbit was moved out is filled again.

The script is made with `autostart=False`, so no ticker runs; `at_repeat` is
called by hand, one call one tick. Every room the script finds is made here,
and none is `settings.DEFAULT_HOME` (checked), so a creature left at the
default home is never at home in one of them by accident.
"""

from django.conf import settings
from evennia.prototypes.prototypes import search_prototype
from evennia.utils import create
from evennia.utils.search import search_tag
from evennia.utils.test_resources import EvenniaTest

from typeclasses.creatures import Creature
from typeclasses.scripts import CreatureSpawnScript
from world import creature_wounds

CREATURE = "typeclasses.creatures.Creature"
ROOM = "typeclasses.rooms.Room"


class _SpawnRooms(EvenniaTest):
    """`self.meadow`, a spawn room for one rabbit; `self.brook`, a room beside it."""

    def setUp(self):
        super().setUp()
        self.meadow = create.create_object(ROOM, key="spawn meadow")
        self.meadow.tags.add("creature_spawn", category="room_flag")
        self.meadow.db.spawn_creatures = {"rabbit": 1}
        self.brook = create.create_object(ROOM, key="spawn brook")
        self.script = create.create_script(CreatureSpawnScript, key="spawn_test",
                                           autostart=False)
        default = int(settings.DEFAULT_HOME.lstrip("#"))
        self.assertNotIn(default, (self.meadow.id, self.brook.id))

    def tick(self):
        self.script.at_repeat()

    def rabbits(self, **where):
        return list(search_tag("rabbit", category="creature").filter(**where))

    def stray(self, key, *, tag="rabbit", home=None, nohome=False):
        """A creature made by hand in the meadow, its home given or none."""
        beast = create.create_object(Creature, key=key, location=self.meadow,
                                     home=home, nohome=nohome)
        beast.tags.add(tag, category="creature")
        return beast


class TestTheSpawnGivesAHome(_SpawnRooms):

    def test_a_spawned_rabbit_has_the_room_for_home(self):
        # The red test, half one: at `47b43b6` the home is the default.
        CreatureSpawnScript._spawn_one("rabbit", self.meadow)
        (rabbit,) = self.rabbits()
        self.assertEqual(rabbit.home, self.meadow)
        self.assertEqual(rabbit.location, self.meadow)


class TestARoomCountsByHome(_SpawnRooms):

    def test_a_room_whose_rabbit_stands_elsewhere_is_not_filled(self):
        # The red test, half two (DRM7): counted by presence, the meadow is
        # short the moment its rabbit leaves, and is filled again.
        self.tick()
        (rabbit,) = self.rabbits()
        rabbit.location = self.brook
        self.tick()
        self.assertEqual(self.rabbits(), [rabbit])
        self.assertEqual(CreatureSpawnScript._count_species(self.meadow, "rabbit"), 1)

    def test_a_room_whose_rabbit_died_is_filled(self):
        self.tick()
        (rabbit,) = self.rabbits()
        rabbit.at_death()
        self.assertEqual(self.rabbits(), [])
        self.tick()
        (again,) = self.rabbits()
        self.assertNotEqual(again.id, rabbit.id)
        self.assertEqual(again.home, self.meadow)

    def test_a_creature_at_home_in_limbo_or_nowhere_is_not_counted(self):
        limbo = create.create_object(ROOM, key="limbo stand-in")
        for key, kwargs in (("limbo rabbit", {"home": limbo}),
                            ("homeless rabbit", {"nohome": True})):
            with self.subTest(key=key):
                beast = self.stray(key, **kwargs)
                self.assertNotEqual(beast.home, self.meadow)
                self.assertEqual(
                    CreatureSpawnScript._count_species(self.meadow, "rabbit"), 0)
                beast.delete()
        self.tick()
        self.assertEqual(len(self.rabbits(db_home=self.meadow)), 1)

    def test_another_species_is_not_counted_as_this_one(self):
        # DRM9: every species counted as one.
        self.stray("hare", tag="hare", home=self.meadow)
        self.assertEqual(CreatureSpawnScript._count_species(self.meadow, "hare"), 1)
        self.assertEqual(CreatureSpawnScript._count_species(self.meadow, "rabbit"), 0)
        self.tick()
        self.assertEqual(len(self.rabbits(db_home=self.meadow)), 1)

    def test_a_rabbit_that_lies_out_or_dying_is_counted(self):
        # DRM10: a count that reads the state. A DYING creature dies by its
        # alarm (`creature_wounds._state_due`), and is deleted then.
        self.tick()
        (rabbit,) = self.rabbits()
        for kind in (creature_wounds.OUT, creature_wounds.DYING):
            with self.subTest(kind=kind):
                rabbit.attributes.add(creature_wounds.STATE, {"kind": kind, "due": 0})
                self.tick()
                self.assertEqual(self.rabbits(), [rabbit])

    def test_a_short_room_gains_one_creature_a_tick(self):
        # As before DR-T2: sparse, one a species a room a tick.
        self.meadow.db.spawn_creatures = {"rabbit": 3}
        self.tick()
        self.assertEqual(len(self.rabbits(db_home=self.meadow)), 1)
        self.tick()
        self.tick()
        self.tick()
        self.assertEqual(len(self.rabbits(db_home=self.meadow)), 3)


class TestEverySpeciesCarriesItsTag(EvenniaTest):

    def test_every_creature_prototype_carries_its_key_in_the_category_creature(self):
        creatures = [p for p in search_prototype(no_db=True)
                     if p.get("typeclass") == CREATURE]
        self.assertIn("rabbit", [p["prototype_key"] for p in creatures])  # vacuity guard
        for proto in creatures:
            with self.subTest(prototype=proto["prototype_key"]):
                tags = [tuple(tag[:2]) for tag in proto.get("tags", [])]
                self.assertIn((proto["prototype_key"], "creature"), tags)

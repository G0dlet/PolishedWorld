"""
Unit tests for `CreatureSpawnScript`'s home and count (Dangerous Rooms DR-T2;
Combat Design DR7 (4), (5); closes OQ-HV2 in code), and a room's wait before
it is filled again (Dangerous Rooms DR-T3; DRD8 (3)).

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
   key as a tag in the category `creature`, the tag the count reads; and
   every row of `world.room_resources.CREATURES` names a prototype that
   `search_prototype` finds by its exact key, whose typeclass is `Creature`
   or a child of it and which carries that tag (Roe Deer Decomposition
   RDD3, RD-T2: a row with no prototype behind it passes every other test,
   and the spawner would ask for an animal it cannot make).
4. TestARoomWaitsBeforeItIsFilled -- a room's `spawn_wait`, in real seconds
   of the server's runtime: the first tick that finds a species short writes
   its stamp in `spawn_missing_since` and fills nothing; a tick fills when the
   wait has passed (DRM11: the wait never read), and the stamp stays as it
   was written (DRM12: written anew each tick); a fill removes the stamp, so
   a second creature missing while the first wait ran waits a whole wait
   from that fill (DRM13: the stamp kept after the fill); a count found
   whole removes it too; the stamp is at the runtime's size (DRM14: the wall
   clock). A room without the field, or with 0, is filled as before DR-T3; a
   wait that is no number fills nothing and writes nothing; two species in a
   room wait each on its own stamp.

Red before green (DR-T2): against `47b43b6` a spawned rabbit's home is not the
room, and a room whose rabbit was moved out is filled again. (DR-T3): against
`6516114` a room with a wait is filled at the first tick. (RD-T2): on a
scratch commit with the roe deer's row and without its prototype, the table's
test fails on `roe_deer`.

Time in class 4 is moved as `tests/test_wound_runtime.py` moves it: the wall
clock stands still and `gametime.SERVER_RUNTIME` is set forward, so a script
that read the wall clock would never see the wait pass.

The script is made with `autostart=False`, so no ticker runs; `at_repeat` is
called by hand, one call one tick. Every room the script finds is made here,
and none is `settings.DEFAULT_HOME` (checked), so a creature left at the
default home is never at home in one of them by accident.
"""

from unittest import mock

from django.conf import settings
from evennia.prototypes.prototypes import search_prototype
from evennia.utils import create, gametime
from evennia.utils.search import search_tag
from evennia.utils.test_resources import EvenniaTest
from evennia.utils.utils import class_from_module

from typeclasses.creatures import Creature
from typeclasses.scripts import CreatureSpawnScript
from world import creature_wounds
from world.room_resources import CREATURES

CREATURE = "typeclasses.creatures.Creature"
ROOM = "typeclasses.rooms.Room"

WALL = 1_800_000_000.0   # the wall clock, standing still
RUN = 5_000.0            # the server's runtime at `at(0)`
WAIT = 600               # a room's wait, in seconds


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
        rabbit.at_death(how=creature_wounds.HOW_BLOW)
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

    def test_every_row_of_the_creature_table_names_a_creature_prototype(self):
        rows = [(biome, row[0]) for biome, table in CREATURES.items() for row in table]
        self.assertIn(("forest", "roe_deer"), rows)  # vacuity guard
        wrong = []
        for biome, key in rows:
            # `search_prototype` matches a part of a key too; the spawner wants this one.
            found = [p for p in search_prototype(key, no_db=True) if p["prototype_key"] == key]
            if len(found) != 1:
                wrong.append((biome, key, f"{len(found)} prototypes"))
                continue
            proto = found[0]
            typeclass = class_from_module(proto.get("typeclass", "")) if proto.get("typeclass") else None
            if not (isinstance(typeclass, type) and issubclass(typeclass, Creature)):
                wrong.append((biome, key, f"typeclass {proto.get('typeclass')}"))
            if (key, "creature") not in [tuple(tag[:2]) for tag in proto.get("tags", [])]:
                wrong.append((biome, key, "no species tag"))
        self.assertEqual(wrong, [])


class TestARoomWaitsBeforeItIsFilled(_SpawnRooms):
    """`self.meadow` waits WAIT seconds; `at(s)` sets the runtime to RUN + s."""

    def setUp(self):
        super().setUp()
        self.meadow.db.spawn_wait = WAIT
        for patcher in (mock.patch("time.time", return_value=WALL),
                        mock.patch.object(gametime, "SERVER_RUNTIME", RUN),
                        mock.patch.object(gametime, "SERVER_RUNTIME_LAST_UPDATED", WALL)):
            patcher.start()
            self.addCleanup(patcher.stop)

    def at(self, seconds):
        gametime.SERVER_RUNTIME = RUN + seconds

    def stamps(self):
        found = self.meadow.attributes.get("spawn_missing_since")
        return dict(found) if found else {}

    def at_home(self):
        return len(self.rabbits(db_home=self.meadow))

    def test_nothing_is_filled_before_the_wait_and_one_after_it(self):
        # The red test (DRM11): at `6516114` the first tick fills the room.
        self.at(0)
        self.tick()
        self.assertEqual(self.at_home(), 0)
        self.at(WAIT - 1)
        self.tick()
        self.assertEqual(self.at_home(), 0)
        self.at(WAIT)
        self.tick()
        self.assertEqual(self.at_home(), 1)
        self.assertEqual(self.stamps(), {})

    def test_the_stamp_is_written_once_at_the_runtimes_size(self):
        # DRM12: written anew each tick, the stamp never ages. DRM14: the
        # wall clock's stamp is WALL, not RUN.
        self.at(0)
        self.tick()
        self.assertEqual(self.stamps(), {"rabbit": RUN})
        self.at(300)
        self.tick()
        self.assertEqual(self.stamps(), {"rabbit": RUN})

    def test_a_second_creature_missing_while_the_first_wait_runs(self):
        # DRM13: a stamp kept after the fill fills the second at the next
        # tick, after 400 seconds missing; removed, the second waits a whole
        # wait from the tick that finds the room short again.
        self.meadow.db.spawn_creatures = {"rabbit": 2}
        first = self.stray("rabbit a", home=self.meadow)
        second = self.stray("rabbit b", home=self.meadow)
        first.delete()
        self.at(0)
        self.tick()
        second.delete()
        self.at(300)
        self.tick()
        self.assertEqual(self.at_home(), 0)
        self.at(WAIT)
        self.tick()
        self.assertEqual(self.at_home(), 1)
        self.assertEqual(self.stamps(), {})
        self.at(WAIT + 300)
        self.tick()
        self.assertEqual(self.at_home(), 1)
        self.assertEqual(self.stamps(), {"rabbit": RUN + WAIT + 300})
        self.at(WAIT + 300 + WAIT - 1)
        self.tick()
        self.assertEqual(self.at_home(), 1)
        self.at(WAIT + 300 + WAIT)
        self.tick()
        self.assertEqual(self.at_home(), 2)
        self.assertEqual(self.stamps(), {})

    def test_a_count_found_whole_removes_the_stamp(self):
        # A builder's creature, or a lowered target: whole without a fill.
        self.at(0)
        self.tick()
        self.assertEqual(self.stamps(), {"rabbit": RUN})
        self.stray("builder's rabbit", home=self.meadow)
        self.at(300)
        self.tick()
        self.assertEqual(self.at_home(), 1)
        self.assertEqual(self.stamps(), {})

    def test_a_room_without_a_wait_is_filled_at_the_first_tick(self):
        for wait in (None, 0):
            with self.subTest(wait=wait):
                if wait is None:
                    self.meadow.attributes.remove("spawn_wait")
                else:
                    self.meadow.db.spawn_wait = wait
                self.at(0)
                self.tick()
                self.assertEqual(self.at_home(), 1)
                self.assertFalse(self.meadow.attributes.has("spawn_missing_since"))
                for rabbit in self.rabbits():
                    rabbit.delete()

    def test_a_wait_that_is_no_number_fills_nothing_and_writes_nothing(self):
        for wait in (-5, "6h", True):
            with self.subTest(wait=wait):
                self.meadow.db.spawn_wait = wait
                for seconds in (0, WAIT, 10 * WAIT):
                    self.at(seconds)
                    self.tick()
                self.assertEqual(self.at_home(), 0)
                self.assertFalse(self.meadow.attributes.has("spawn_missing_since"))

    def test_two_species_in_a_room_wait_each_on_its_own_stamp(self):
        # STOPP 0, choice 1. The hare is never due here, so no hare is spawned
        # (there is no hare prototype).
        self.meadow.db.spawn_creatures = {"rabbit": 1, "hare": 1}
        hare = self.stray("hare", tag="hare", home=self.meadow)
        self.at(0)
        self.tick()
        hare.delete()
        self.at(300)
        self.tick()
        self.assertEqual(self.stamps(), {"rabbit": RUN, "hare": RUN + 300})
        self.at(WAIT)
        self.tick()
        self.assertEqual(self.at_home(), 1)
        self.assertEqual(self.stamps(), {"hare": RUN + 300})

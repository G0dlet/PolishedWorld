"""
The drying rack (Food Decomposition FO-T8; FOD5, Cooking CP11).

A rack is made from sticks and twine, set down outdoors, and hung with fresh
raw meat; the hung piece is stamped with the drying counter and with who hung
it. What the stamp becomes is FO-T9's (tests/test_drying.py).

The game's clock is pinned as `tests/test_decay.py` pins it (`RecordMixin`:
room1 is a summer field, outdoors; room2 a cellar), and every age is moved
with `decay.age_by`, the one expression the in-game protocol uses too (DKD5).
`put` and `get` run as commands and each test reads the caller's whole
output, line for line: a second line after a refusal that said why fails.

- TestTheRackIsMade -- the recipe: ungated, floor 0, twenty seconds, no
  tool; one rack on every tier; four sticks and two twine spent.
- TestWhatMayHang -- the three meats hang, and the eight fish; a rack that is carried or indoors
  (FOM30, FOM59), a thing with no dried form, a piece that is turning
  (FOM31) or off, and a seventh piece (FOM32) are each refused with a line of
  their own.
- TestTheStamp -- the drying counter and not the exposed one (FOM34), and who
  hung it; gone when the piece is taken down (FOM58); a fault there is logged
  and the move stands.
- TestWhichPieceIsHung -- the oldest that may hang, before one that may not
  (FOM56) and before a fresher (FOM57); a piece picked by number is that
  piece; a sack still takes the first.
- TestARackThatHoldsMeat -- taken up loaded (FOM33); empty it is.
- TestTakenDownBeforeItIsDone -- the same raw meat, with the age it has now.
- TestTheDriedForms -- every raw form is a food that exists, and the table
  is not read as a prototype.
"""

from unittest import mock

from evennia import create_object
from evennia.contrib.game_systems.crafting.crafting import (
    _load_recipes,
    _RECIPE_CLASSES,
    craft,
)
from evennia.prototypes.prototypes import search_prototype
from evennia.prototypes.spawner import spawn
from evennia.utils.test_resources import EvenniaCommandTest, EvenniaTest

from commands.inventory_commands import CmdGet, CmdPut
from tests.test_decay import RecordMixin
from typeclasses.consumables import Food
from world import decay
from world.prototypes import DRIED_FORMS

MEATS = ("rabbit_meat", "wolf_meat", "deer_meat")
FISH = (
    "mackerel", "garfish", "flounder", "pollack",
    "sea_bass", "grey_mullet", "cod", "conger",
)
HANGS = "You hang a raw venison on a drying rack."
CARRIED = "Set the rack down first."
INDOORS = "Nothing dries indoors. The rack must stand in the open."
NOT_MEAT = "Only raw meat and fish can be hung to dry."
TURNING = "It has begun to turn. Only what is fresh is worth drying."
OFF = "It has gone off, and is past drying."
FULL = "There is no room left on the rack."
LOADED = "Take down what hangs on the rack first."

# d100 faces for each tier at Craft 20 with no modifier, as tests/test_bandage.py.
FACES = (("critical", 1), ("success", 15), ("failure", 50), ("fumble", 100))


class RackMixin(RecordMixin):
    """char1 stands in the summer field by a rack; the sky is clear."""

    def setUp(self):
        super().setUp()
        self.char1.location = self.field
        self.rack = spawn("drying_rack")[0]
        self.rack.move_to(self.field, quiet=True)

    def piece(self, hours=0, proto="deer_meat"):
        piece = spawn(proto)[0]
        piece.move_to(self.char1, quiet=True)
        decay.age_by(piece, hours)
        return piece

    def put(self, args="venison in rack"):
        return self.call(CmdPut(), args).splitlines()

    def get(self, args):
        return self.call(CmdGet(), args).splitlines()

    def ages(self, holder):
        return [round(p.age_hours) for p in holder.contents if isinstance(p, Food)]


class TestTheRackIsMade(EvenniaTest):
    character_typeclass = "typeclasses.characters.Character"

    def materials(self):
        things = spawn(*["stick"] * 4, *["twine"] * 2)
        for thing in things:
            thing.location = self.char1
        return things

    def test_one_rack_on_every_tier_for_four_sticks_and_two_twine(self):
        self.assertFalse(self.char1.knows_recipe("drying rack"))
        for tier, face in FACES:
            with self.subTest(tier=tier):
                things = self.materials()
                self.char1.skills.get("craft").current = 20
                with mock.patch("world.skillcheck.randint", return_value=face):
                    result = craft(self.char1, "drying rack", *things)
                self.assertTrue(result)
                (rack,) = result
                self.assertEqual(rack.key, "drying rack")
                self.assertEqual(rack.location, self.char1)
                self.assertEqual(rack.db.enc, 2)
                self.assertEqual([t.pk for t in things], [None] * 6)
                rack.delete()

    def test_three_sticks_are_too_few(self):
        things = self.materials()
        things[0].delete()
        self.assertFalse(craft(self.char1, "drying rack", *things[1:]))

    def test_the_recipe_shuts_no_one_out(self):
        _load_recipes()
        recipe = _RECIPE_CLASSES["drying rack"]
        self.assertEqual(
            (recipe.discipline, recipe.min_skill, recipe.craft_duration,
             recipe.tool_tag, recipe.requires_knowledge),
            ("woodwork", 0, 20, None, False))


class TestWhatMayHang(RackMixin, EvenniaCommandTest):
    def assertRefused(self, piece, line, args="venison in rack"):
        self.assertEqual(self.put(args), [line])
        self.assertEqual(piece.location, self.char1)

    def test_the_three_meats_hang(self):
        for proto in MEATS:
            with self.subTest(proto=proto):
                piece = self.piece(proto=proto)
                self.assertEqual(
                    self.put("meat on rack"),
                    [f"You hang a {piece.key} on a drying rack."])
                self.assertEqual(piece.location, self.rack)

    def test_the_eight_fish_hang(self):
        faults = []
        for proto in FISH:
            piece = self.piece(proto=proto)
            said = self.put("fish on rack")
            if said != [f"You hang a {piece.key} on a drying rack."]:
                faults.append((proto, said))
            piece.delete()
        self.assertEqual(faults, [])

    def test_a_carried_rack(self):
        piece = self.piece()
        self.rack.move_to(self.char1, quiet=True)
        self.assertRefused(piece, CARRIED)

    def test_a_rack_indoors(self):
        piece = self.piece()
        self.char1.location = self.cellar
        self.rack.move_to(self.cellar, quiet=True)
        self.assertRefused(piece, INDOORS)

    def test_berries_and_a_stick(self):
        self.assertRefused(self.piece(proto="berries"), NOT_MEAT, "berries in rack")
        stick = spawn("stick")[0]
        stick.location = self.char1
        self.assertRefused(stick, NOT_MEAT, "stick in rack")

    def test_a_sack(self):
        sack = spawn("sack")[0]
        sack.location = self.char1
        self.assertRefused(sack, NOT_MEAT, "sack in rack")

    def test_the_last_fresh_hour_and_the_first_turning_one(self):
        self.assertRefused(self.piece(24), TURNING)
        self.piece(23)
        self.assertEqual(self.put(), [HANGS])
        self.assertEqual(self.ages(self.rack), [23])

    def test_a_piece_gone_off(self):
        self.assertRefused(self.piece(48), OFF)

    def test_a_seventh_piece(self):
        pieces = [self.piece() for _ in range(7)]
        self.assertEqual(
            self.put("7 venison in rack"),
            [FULL, "You hang six raw venisons on a drying rack."])
        self.assertEqual(len(self.rack.contents), 6)
        self.assertEqual([p.location for p in pieces].count(self.char1), 1)


class TestTheStamp(RackMixin, EvenniaCommandTest):
    def test_the_drying_counter_and_who_hung_it(self):
        piece = self.piece()
        self.at_hour(5)                     # five clear hours of summer: 10
        self.script.set_weather("raining")
        self.at_hour(8)                     # three of rain: exposed 19, drying 10
        self.put()
        self.assertAlmostEqual(piece.db.hung["drying"], 10.0)
        self.assertAlmostEqual(decay.counter("exposed"), 19.0)
        self.assertEqual(piece.db.hung["by"], self.char1)

    def test_it_is_gone_when_the_piece_is_taken_down(self):
        piece = self.piece()
        self.put()
        self.assertTrue(piece.db.hung)
        self.assertEqual(
            self.get("venison from rack"),
            ["You get a raw venison from a drying rack."])
        self.assertFalse(piece.attributes.has("hung"))

    def test_a_fault_is_logged_and_the_move_stands(self):
        piece = self.piece()
        with mock.patch.object(decay, "counter", side_effect=RuntimeError("clock")), \
                mock.patch("typeclasses.drying_rack.logger.log_trace") as trace:
            self.assertTrue(piece.move_to(self.rack, quiet=True))
        self.assertTrue(trace.called)
        self.assertEqual(piece.location, self.rack)


class TestWhichPieceIsHung(RackMixin, EvenniaCommandTest):
    def setUp(self):
        super().setUp()
        for hours in (30, 2, 20):
            self.piece(hours)

    def test_the_oldest_that_may_hang(self):
        self.assertEqual(self.put(), [HANGS])
        self.assertEqual(self.ages(self.rack), [20])

    def test_a_number_hangs_what_may_and_then_says_why_it_stopped(self):
        self.assertEqual(
            self.put("3 venison on rack"),
            [TURNING, "You hang two raw venisons on a drying rack."])
        self.assertEqual(self.ages(self.rack), [20, 2])
        self.assertEqual(self.ages(self.char1), [30])

    def test_a_piece_picked_by_its_number_is_that_piece(self):
        self.assertEqual(self.put("2-venison in rack"), [HANGS])
        self.assertEqual(self.ages(self.rack), [2])

    def test_a_sack_takes_the_first_as_before(self):
        sack = spawn("sack")[0]
        sack.location = self.field
        self.assertEqual(
            self.put("venison in sack"), ["You put a raw venison in a large sack."])
        self.assertEqual(self.ages(sack), [30])


class TestARackThatHoldsMeat(RackMixin, EvenniaCommandTest):
    def test_loaded_it_stays_and_empty_it_comes(self):
        self.piece()
        self.put()
        self.assertEqual(self.get("rack"), [LOADED])
        self.assertEqual(self.rack.location, self.field)
        self.get("venison from rack")
        self.assertEqual(self.get("rack"), ["You pick up a drying rack."])
        self.assertEqual(self.rack.location, self.char1)


class TestTakenDownBeforeItIsDone(RackMixin, EvenniaCommandTest):
    def test_it_is_the_raw_meat_it_was_with_the_age_it_has_now(self):
        piece = self.piece(3)
        self.put()
        self.script.set_weather("raining")
        self.at_hour(4)                     # on the rack: 3 an hour
        self.get("venison from rack")
        self.assertEqual(piece.key, "raw venison")
        self.assertAlmostEqual(piece.age_hours, 15.0)
        self.at_hour(6)                     # in the pack: 2 an hour
        self.assertAlmostEqual(piece.age_hours, 19.0)


class TestTheDriedForms(EvenniaTest):
    def test_every_raw_form_is_a_food_that_exists(self):
        self.assertEqual(
            sorted(raw for raw, _ in DRIED_FORMS), sorted(MEATS + FISH))
        for raw, _ in DRIED_FORMS:
            self.assertIsInstance(spawn(raw)[0], Food)

    def test_the_table_is_no_prototype(self):
        self.assertEqual(search_prototype("dried_forms"), [])

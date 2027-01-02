"""
world/activity_report.py (Launch Minimum L2.3).

Plain ``TestCase``: the report is a file reader with no Evennia or Django in
it, so nothing here needs a database. The exceptions are the two pins of the
report's copies: ``TestKindsPinned.test_copy_matches_activity_log``, which
imports ``world.activity_log`` inside the test (Django is configured under
``evennia test``) to pin ``KINDS`` to the original, and
``TestNotSpeciesPinned``, an ``EvenniaTest`` that drives
``characters._cause_of`` down every road that names no species to pin
``NOT_SPECIES`` (DR-T6).

The fixture is twenty lines in exactly the shapes the sixteen sites write
(L2.2, read live from the protocols), over three game-months chosen so that
month 1 occurs in two game years (0229-01 and 0230-01): a report that grouped
on the month number alone would merge them. Trades: three priced hoods in
0229-01 (10, 12, 30 copper -- median 12, mean 17.3), one priced knife in
0230-01 given by part_b (the mirror case), and one barter with coin on both
sides in 0229-02, which the price list must skip and count as *mixed*.
``dismantle`` and ``repair`` are absent on purpose, so the census has something
to report; so is ``treat`` (Healing HL-T11, the seventeenth site), which the
report counts as it counts any kind and has no view of its own for, as it has
none for ``sweep`` (Coin DL-T2) and ``sleep`` (Sleep and Bedroll NI-T3); and so are ``death`` and ``slay`` (Dangerous
Rooms DR-T4, DR-T5), so the fixture is also the file from before DR, whose
three new sections read ``(none)`` (``TestOldFile``). The fixture's years all
have three digits, which hid an ordering bug the live clock (year 1) exposed;
``TestMonthOrder`` crosses the digit boundary.

``DR_LINES`` is a second fixture, thirteen lines in the shapes DR-T4 and DR-T5
write, for DR-T6's three views (DR13; DRD10 (4)): deaths per room and cause,
creatures slain per species and how, and the pair for each species -- players
killed against creatures slain in a fight, OQ-DR3's question. Ann dies twice,
in two rooms, so a count by actor shows (DRM26); two of the wolf's three
deaths are by the clock, ``blood`` with ``after`` (DRM27); two of the rabbit's
three are hunts (DRM28). Choices at DR-T6's STOPP 0 (2026-12-05).

Projectiles PJ-T2 (PJ12, PJD16; choices at its STOPP 0, 2026-12-09):
``TestPair`` reads a wolf shot dead as slain in a fight, the task's red;
``TestPairHowPinned`` holds ``PAIR_HOW`` to the door's words and the
alarm's, ``creature_wounds.DOOR_HOWS | {HOW_WOUNDS}``, as ``KINDS`` and
``NOT_SPECIES`` are held; ``TestCrafted`` reads ``CRAFT_LINES``, crafts and
products per recipe, a craft with no product still a craft, and odd fields
counted as crafts with no products -- ``"sling bullet"`` as a string is no
twelve products. PJM5-PJM9 name the class that kills each.

Mutations LM-R1-R7 (STOPP 0, 2026-11-01) and LM-R8 (STOPP 1, 2026-11-02) name
the class that kills each.
"""

import json
import os
import pathlib
import subprocess
import sys
import tempfile
from unittest import TestCase

from evennia.utils.test_resources import EvenniaTest

from world import activity_report

ROOT = pathlib.Path(__file__).resolve().parents[1]

ANN = ["#7", "Ann"]
BO = ["#8", "Bo"]
CORPSE = ["#31", "corpse of Ann"]
M1 = {"year": 229, "month": 1, "day": 3, "hour": 9}
M2 = {"year": 229, "month": 2, "day": 14, "hour": 17}
M3 = {"year": 230, "month": 1, "day": 2, "hour": 11}


def _line(kind, actor, gt, **fields):
    """One log line in the envelope ``world.activity_log.record`` writes."""
    entry = {
        "ts": "2026-11-01T12:00:00.000+00:00",
        "gt": gt,
        "kind": kind,
        "actor": actor,
        "room": "#2",
        **fields,
    }
    return json.dumps(entry, ensure_ascii=False)


def _trade(gt, a_items, a_copper, b_items, b_copper):
    """A trade line between Ann (part_a, the actor) and Bo (part_b)."""
    return _line(
        "trade", ANN, gt, part_a=ANN, part_b=BO,
        a_items=a_items, b_items=b_items, a_copper=a_copper, b_copper=b_copper,
    )


FIXTURE = [
    # gather x3
    _line("gather", ANN, M1, command="forage", node="berry bush",
          prototype="WILD_BERRIES", yields=["wild berries"], success=True),
    _line("gather", ANN, M1, command="harvest", node="deer carcass",
          prototype="RAW_HIDE", yields=["raw hide"], success=True, part="hide"),
    _line("gather", BO, M2, command="forage", node="herb patch",
          prototype="HEALING_HERB", yields=["healing herb"], success=True),
    # craft x2
    _line("craft", ANN, M1, recipe="leather hood", consumed=["tanned leather"],
          product=["leather hood"], quality=52, tier="standard", duration=30),
    _line("craft", BO, M3, recipe="iron knife", consumed=["iron ingot"],
          product=["iron knife"], quality=61, tier="fine", duration=45),
    # trade x5: three priced hoods, one coin-on-both-sides (mixed), one mirrored knife
    _trade(M1, ["leather hood"], 0, [], 10),
    _trade(M1, ["leather hood"], 0, [], 12),
    _trade(M1, ["leather hood"], 0, [], 30),
    _trade(M2, ["leather hood"], 5, [], 20),
    _trade(M3, [], 25, ["iron knife"], 0),
    # work x3
    _line("work", ANN, M1, task="haul", copper=5, treasury="#10"),
    _line("work", ANN, M2, task="sweep", copper=3, treasury="#10"),
    _line("work", BO, M3, task="haul", copper=5, treasury="#10"),
    # consume x2
    _line("consume", ANN, M1, verb="eat", item="wild berries", gauge="hunger", delta=8),
    _line("consume", BO, M2, verb="drink", item="waterskin", gauge="thirst",
          delta=15, charges_left=4),
    # crumble, knowledge
    _line("crumble", CORPSE, M3, owner=7, lost=["iron knife"]),
    _line("knowledge", BO, M3, verb="learn", recipe="leather hood",
          medium="scroll", carrier="#44"),
    # improve x3
    _line("improve", ANN, M1, skill="survival", old=34, new=35, xp=6),
    _line("improve", ANN, M2, skill="survival", old=35, new=36, xp=7),
    _line("improve", BO, M3, skill="craft", old=41, new=42, xp=6),
]

CY = ["#9", "Cy"]
WOLF = ["#60", "wolf"]
RABBIT = ["#61", "rabbit"]
DEN = "#50"
PATH = "#51"


def _death(actor, room, cause, **fields):
    """A ``death`` line as DR-T4 writes it; the room is the envelope's."""
    entry = json.loads(_line("death", actor, M1, cause=cause, **fields))
    entry["room"] = room
    return json.dumps(entry, ensure_ascii=False)


def _slay(actor, room, species, by, how):
    """A ``slay`` line as DR-T5 writes it; the actor is the creature."""
    entry = json.loads(_line("slay", actor, M1, species=species, by=by, how=how))
    entry["room"] = room
    return json.dumps(entry, ensure_ascii=False)


DR_LINES = [
    # death x7
    _death(ANN, DEN, "wolf"),
    _death(BO, DEN, "blood", after="wolf"),
    _death(ANN, PATH, "blood", after="wolf"),
    _death(BO, "#2", "thirst"),
    _death(BO, "#2", "character"),
    _death(CY, DEN, "blood", after=None),
    _death(CY, "#10", "hunger+thirst"),
    # slay x6
    _slay(WOLF, DEN, "wolf", ANN, "blow"),
    _slay(WOLF, PATH, "wolf", None, "wounds"),
    _slay(RABBIT, "#2", "rabbit", ANN, "hunt"),
    _slay(RABBIT, "#2", "rabbit", BO, "hunt"),
    _slay(RABBIT, "#2", "rabbit", BO, "blow"),
    _slay(["#62", "thing"], "#2", "unknown", ANN, "blow"),
]


def _craft(actor, recipe, product, **fields):
    """A ``craft`` line as ``crafting_base`` writes it (L2.2); odd fields by hand."""
    return _line("craft", actor, M1, recipe=recipe, consumed=["lump of clay"],
                 product=product, quality=50, tier="success", duration=20, **fields)


CRAFT_LINES = [
    _craft(ANN, "sling bullet", ["sling bullet"] * 10),
    _craft(BO, "sling bullet", ["sling bullet"] * 5),
    _craft(ANN, "leather hood", ["leather hood"]),
    _craft(BO, "leather hood", []),                  # failed: a craft, no product
]


def _write(lines):
    """Write lines to a temporary file and return its path (caller removes it)."""
    handle = tempfile.NamedTemporaryFile(
        "w", suffix=".jsonl", delete=False, encoding="utf-8"
    )
    with handle:
        handle.write("".join(line + "\n" for line in lines))
    return handle.name


class _FileTest(TestCase):
    """Writes ``LINES`` to a temp file and aggregates it through ``main``'s path."""

    LINES = FIXTURE

    def setUp(self):
        self.path = _write(self.LINES)
        self.addCleanup(os.remove, self.path)
        with open(self.path, encoding="utf-8") as handle:
            self.agg = activity_report.aggregate(handle)


class TestFixtureCounts(_FileTest):
    """Counts per kind and per (year, month). Pressured by LM-R3 (year dropped)."""

    def test_fixture_is_twenty_lines(self):
        self.assertEqual(len(FIXTURE), 20)
        self.assertEqual(self.agg["lines"], 20)
        self.assertEqual(self.agg["malformed"], 0)

    def test_counts_per_kind(self):
        self.assertEqual(
            self.agg["kinds"],
            {"consume": 2, "craft": 2, "crumble": 1, "gather": 3,
             "improve": 3, "knowledge": 1, "trade": 5, "work": 3},
        )

    def test_counts_per_game_month_keep_the_year(self):
        months = self.agg["months"]
        self.assertEqual(list(months), ["0229-01", "0229-02", "0230-01"])
        self.assertEqual(
            months["0229-01"],
            {"consume": 1, "craft": 1, "gather": 2, "improve": 1, "trade": 3, "work": 1},
        )
        self.assertEqual(
            months["0229-02"],
            {"consume": 1, "gather": 1, "improve": 1, "trade": 1, "work": 1},
        )
        self.assertEqual(
            months["0230-01"],
            {"craft": 1, "crumble": 1, "improve": 1, "knowledge": 1, "trade": 1, "work": 1},
        )


class TestMonthOrder(TestCase):
    """
    Month listings are chronological across a digit boundary. Pressured by
    LM-R8 (year not zero-padded): unpadded, "10-01" sorts before "9-13".
    """

    def test_months_sort_across_a_digit_boundary(self):
        y9 = {"year": 9, "month": 13, "day": 1, "hour": 8}
        y10 = {"year": 10, "month": 1, "day": 1, "hour": 8}
        y1 = {"year": 1, "month": 2, "day": 1, "hour": 8}
        lines = [
            _trade(y10, ["leather hood"], 0, [], 14),
            _trade(y9, ["leather hood"], 0, [], 11),
            _trade(y1, ["leather hood"], 0, [], 9),
        ]
        agg = activity_report.aggregate(lines)
        expected = ["0001-02", "0009-13", "0010-01"]
        self.assertEqual(list(agg["months"]), expected)
        self.assertEqual(list(agg["prices"]["leather hood"]), expected)


class TestPriceList(_FileTest):
    """
    The two price rows and the skipped barter. Pressured by LM-R1 (coin on the
    item side allowed), LM-R2 (mirror case dropped) and LM-R4 (median -> mean).
    """

    def test_exactly_two_price_rows(self):
        self.assertEqual(
            self.agg["prices"],
            {
                "iron knife": {"0230-01": {"n": 1, "min": 25, "median": 25, "max": 25}},
                "leather hood": {"0229-01": {"n": 3, "min": 10, "median": 12, "max": 30}},
            },
        )

    def test_coin_on_both_sides_is_mixed(self):
        self.assertEqual(self.agg["trades"], {"priced": 4, "mixed": 1})
        self.assertNotIn("0229-02", self.agg["prices"]["leather hood"])


class TestPriceRule(TestCase):
    """``price_of`` on single lines: what states a price and what does not."""

    def _price(self, a_items, a_copper, b_items, b_copper):
        line = _trade(M1, a_items, a_copper, b_items, b_copper)
        return activity_report.price_of(json.loads(line))

    def test_item_for_coin_both_ways(self):
        self.assertEqual(self._price(["hood"], 0, [], 9), ("hood", 9))
        self.assertEqual(self._price([], 9, ["hood"], 0), ("hood", 9))

    def test_null_copper_on_the_item_side_reads_as_zero(self):
        self.assertEqual(self._price(["hood"], None, [], 9), ("hood", 9))

    def test_shapes_that_state_no_price(self):
        self.assertIsNone(self._price(["hood", "hood"], 0, [], 18))  # two items
        self.assertIsNone(self._price(["hood"], 0, ["knife"], 0))    # item for item
        self.assertIsNone(self._price(["hood"], 0, [], 0))           # a gift
        self.assertIsNone(self._price([], 5, [], 9))                 # coin for coin
        self.assertIsNone(self._price(["hood"], 0, ["knife"], 9))    # item+coin for item
        self.assertIsNone(self._price(["hood"], 0, [], "9"))         # bad type
        self.assertIsNone(self._price(["hood"], 0, [], True))        # bool is not copper


class TestWorkAndImprove(_FileTest):
    """Copper paid per actor and per task; improve ticks and xp per skill."""

    def test_work_per_actor_and_per_task(self):
        self.assertEqual(
            self.agg["work"],
            {"by_actor": {"#7 Ann": 8, "#8 Bo": 5}, "by_task": {"haul": 10, "sweep": 3}},
        )

    def test_improve_per_skill(self):
        self.assertEqual(
            self.agg["improve"],
            {"craft": {"ticks": 1, "xp": 6}, "survival": {"ticks": 2, "xp": 13}},
        )


class TestCensus(_FileTest):
    """Kinds seen against ``KINDS``."""

    LINES = FIXTURE + [_line("haggle", ANN, M1)]

    def test_missing_and_unknown(self):
        census = self.agg["census"]
        self.assertEqual(census["missing"], ["death", "dismantle", "repair", "slay", "sleep", "sweep", "treat"])
        self.assertEqual(census["unknown"], ["haggle"])
        self.assertEqual(len(census["seen"]), 8)
        self.assertEqual(self.agg["kinds"]["haggle"], 1)


class TestEmptyFile(_FileTest):
    """An empty file is a report of zeros, not an exception."""

    LINES = []

    def test_zeros(self):
        agg = self.agg
        self.assertEqual((agg["lines"], agg["malformed"]), (0, 0))
        self.assertEqual(agg["kinds"], {})
        self.assertEqual(agg["months"], {})
        self.assertEqual(agg["prices"], {})
        self.assertEqual(agg["trades"], {"priced": 0, "mixed": 0})
        self.assertEqual(agg["work"], {"by_actor": {}, "by_task": {}})
        self.assertEqual(agg["improve"], {})
        self.assertEqual((agg["deaths"], agg["slain"], agg["pair"]), ({}, {}, {}))
        self.assertEqual(agg["crafted"], {})
        self.assertEqual(agg["census"]["missing"], sorted(activity_report.KINDS))

    def test_render_does_not_raise(self):
        text = activity_report.render(self.agg, "empty.jsonl")
        self.assertIn("lines 0 · malformed 0", text)
        self.assertIn("trades: 0 priced · 0 mixed", text)


class TestMalformedLines(_FileTest):
    """A malformed line is counted and skipped, not fatal. Pressured by LM-R5."""

    LINES = (
        FIXTURE[:10]
        + [
            "{not json",
            "[1, 2, 3]",
            json.dumps({"kind": "gather"}),                        # no gt
            json.dumps({"kind": "gather", "gt": {"year": 229}}),   # no month
            json.dumps({"kind": 7, "gt": M1}),                      # kind not a str
            "",                                                     # blank: not counted
        ]
        + FIXTURE[10:]
    )

    def test_counted_and_skipped(self):
        self.assertEqual(self.agg["malformed"], 5)
        self.assertEqual(self.agg["lines"], 20)
        self.assertEqual(self.agg["kinds"]["gather"], 3)


class TestRender(_FileTest):
    """The text report shows the aggregates; ``--json`` round-trips them."""

    def test_text_has_the_price_rows_and_the_census(self):
        text = activity_report.render(self.agg, "fixture.jsonl")
        self.assertIn("median 12", text)
        self.assertIn("trades: 4 priced · 1 mixed", text)
        self.assertIn("census: 8 of 15 kinds seen; missing: death, dismantle, repair, slay, sleep, sweep, treat", text)

    def test_aggregates_are_json(self):
        self.assertEqual(json.loads(json.dumps(self.agg)), self.agg)


class TestDeaths(_FileTest):
    """Deaths per room and cause. Pressured by DRM26 (counted by actor)."""

    LINES = DR_LINES

    def test_per_room_and_cause(self):
        self.assertEqual(
            self.agg["deaths"],
            {
                "#2": {"character": 1, "thirst": 1},
                "#10": {"hunger+thirst": 1},
                DEN: {"blood (?)": 1, "blood (wolf)": 1, "wolf": 1},
                PATH: {"blood (wolf)": 1},
            },
        )

    def test_rooms_in_dbref_order(self):
        self.assertEqual(list(self.agg["deaths"]), ["#2", "#10", DEN, PATH])


class TestSlain(_FileTest):
    """Creatures slain per species and how; every ``how``, the hunt too."""

    LINES = DR_LINES

    def test_per_species_and_how(self):
        self.assertEqual(
            self.agg["slain"],
            {
                "rabbit": {"blow": 1, "hunt": 2},
                "unknown": {"blow": 1},
                "wolf": {"blow": 1, "wounds": 1},
            },
        )


class TestPair(_FileTest):
    """
    Players killed against creatures slain in a fight, per species (OQ-DR3).
    Pressured by DRM27 (``after`` not counted) and DRM28 (the hunt counted).
    """

    LINES = DR_LINES

    def test_the_pair(self):
        self.assertEqual(
            self.agg["pair"],
            {
                "rabbit": {"killed": 0, "slain": 1},
                "wolf": {"killed": 3, "slain": 2},
            },
        )

    def test_blood_after_a_species_counts_for_it(self):
        self.assertEqual(self.agg["pair"]["wolf"]["killed"], 3)

    def test_a_hunt_is_not_a_fight(self):
        self.assertEqual(self.agg["pair"]["rabbit"]["slain"], 1)

    def test_a_shot_is_slain_in_a_fight(self):
        # PJ-T2's red (PJD16 (1)): before it, a wolf shot dead read *slain 0*.
        agg = activity_report.aggregate(DR_LINES + [_slay(WOLF, DEN, "wolf", ANN, "shot")])
        self.assertEqual((agg["pair"]["wolf"], agg["slain"]["wolf"]),
                         ({"killed": 3, "slain": 3},
                          {"blow": 1, "shot": 1, "wounds": 1}))

    def test_an_unbeaten_species_has_its_row(self):
        agg = activity_report.aggregate([_death(ANN, DEN, "wolf")])
        self.assertEqual(agg["pair"], {"wolf": {"killed": 1, "slain": 0}})

    def test_causes_that_are_no_species_have_no_row(self):
        pair = self.agg["pair"]
        for word in activity_report.NOT_SPECIES:
            self.assertNotIn(word, pair)

    def test_a_new_cause_shows_as_its_own_row(self):
        agg = activity_report.aggregate([_death(ANN, DEN, "fall")])
        self.assertEqual(agg["pair"], {"fall": {"killed": 1, "slain": 0}})

    def test_text(self):
        text = activity_report.render(self.agg, "dr.jsonl")
        self.assertIn(f"  {DEN:<20} blood (?) 1 · blood (wolf) 1 · wolf 1", text)
        self.assertIn(f"  {'wolf':<20} blow 1 · wounds 1", text)
        self.assertIn(f"  {'wolf':<20} killed 3 · slain 2", text)
        self.assertIn(f"  {'rabbit':<20} killed 0 · slain 1", text)

    def test_aggregates_are_json(self):
        self.assertEqual(json.loads(json.dumps(self.agg)), self.agg)


class TestOddFields(TestCase):
    """
    A line whose envelope is whole and whose field is missing or odd is
    counted and shown as ``str()`` of the value, and never makes a species.
    """

    def test_missing_fields_read_as_none(self):
        no_cause = json.loads(_death(ANN, DEN, "x"))
        del no_cause["cause"]
        no_how = json.loads(_slay(WOLF, DEN, "wolf", ANN, "blow"))
        del no_how["how"]
        no_species = json.loads(_slay(WOLF, DEN, "wolf", ANN, "blow"))
        del no_species["species"]
        agg = activity_report.aggregate(
            json.dumps(entry) for entry in (no_cause, no_how, no_species)
        )
        self.assertEqual(agg["malformed"], 0)
        self.assertEqual(agg["deaths"], {DEN: {"None": 1}})
        self.assertEqual(agg["slain"], {"None": {"blow": 1}, "wolf": {"None": 1}})
        self.assertEqual(agg["pair"], {})

    def test_odd_after_reads_as_unknown_source(self):
        lines = [
            _death(ANN, DEN, "blood"),                    # after missing
            _death(BO, DEN, "blood", after=["wolf"]),     # after not a string
            _death(CY, DEN, "blood", after=""),           # after empty
        ]
        agg = activity_report.aggregate(lines)
        self.assertEqual(agg["deaths"], {DEN: {"blood (?)": 3}})
        self.assertEqual(agg["pair"], {})

    def test_odd_types_make_no_species(self):
        lines = [
            _death(ANN, DEN, ["wolf"]),
            _death(ANN, DEN, ""),
            _slay(WOLF, DEN, ["wolf"], ANN, "blow"),
            _slay(WOLF, DEN, "wolf", ANN, ["blow"]),
        ]
        agg = activity_report.aggregate(lines)
        self.assertEqual(agg["malformed"], 0)
        self.assertEqual(agg["pair"], {})

    def test_a_line_without_a_room(self):
        agg = activity_report.aggregate([_death(ANN, None, "thirst")])
        self.assertEqual(agg["deaths"], {"None": {"thirst": 1}})
        self.assertEqual(json.loads(json.dumps(agg)), agg)


class TestCrafted(_FileTest):
    """
    Crafts and products per recipe (PJD16 (3)). Pressured by PJM7 (products
    counted as crafts), PJM8 (a craft with no product not counted) and PJM9
    (an odd field raising).
    """

    LINES = CRAFT_LINES

    def test_crafts_and_products_per_recipe(self):
        self.assertEqual(
            self.agg["crafted"],
            {
                "leather hood": {"crafts": 2, "products": 1},
                "sling bullet": {"crafts": 2, "products": 15},
            },
        )

    def test_the_first_fixture(self):
        agg = activity_report.aggregate(FIXTURE)
        self.assertEqual(
            agg["crafted"],
            {"iron knife": {"crafts": 1, "products": 1},
             "leather hood": {"crafts": 1, "products": 1}},
        )

    def test_odd_fields_are_crafts_with_no_products(self):
        no_product = json.loads(_craft(ANN, "sling bullet", []))
        del no_product["product"]
        no_recipe = json.loads(_craft(ANN, "x", ["sling bullet"]))
        del no_recipe["recipe"]
        lines = [
            _craft(ANN, "sling bullet", "sling bullet"),   # a string: not twelve
            _craft(ANN, "sling bullet", None),
            _craft(ANN, "sling bullet", {"sling bullet": 10}),
            json.dumps(no_product),
            json.dumps(no_recipe),
        ]
        agg = activity_report.aggregate(lines)
        self.assertEqual(agg["malformed"], 0)
        self.assertEqual(
            agg["crafted"],
            {"None": {"crafts": 1, "products": 1},
             "sling bullet": {"crafts": 4, "products": 0}},
        )

    def test_text(self):
        text = activity_report.render(self.agg, "craft.jsonl")
        self.assertIn("crafted (per recipe: crafts · products made, not what was used)", text)
        self.assertIn(f"  {'sling bullet':<20} crafts 2 · products 15", text)
        self.assertIn(f"  {'leather hood':<20} crafts 2 · products 1", text)

    def test_aggregates_are_json(self):
        self.assertEqual(json.loads(json.dumps(self.agg)), self.agg)


class TestOldFile(_FileTest):
    """A file with neither kind: every section as before, the three new ones empty."""

    NEW = (
        "deaths (per room and cause)",
        "slain (per species and how)",
        "pair (players killed · slain in a fight)",
    )

    def test_sections_in_order_and_empty(self):
        lines = activity_report.render(self.agg, "fixture.jsonl").split("\n")
        order = [
            "per kind", "per game-month",
            "price list (copper; one item against coin only)",
            "work (copper paid)", "improve (ticks per skill)",
            "crafted (per recipe: crafts · products made, not what was used)",
            *self.NEW,
        ]
        indices = [lines.index(header) for header in order]
        self.assertEqual(indices, sorted(indices))
        for header in self.NEW:
            self.assertEqual(lines[lines.index(header) + 1], "  (none)")
        self.assertTrue(lines[-1].startswith("census: "))
        self.assertEqual(
            (self.agg["deaths"], self.agg["slain"], self.agg["pair"]), ({}, {}, {})
        )


class TestNotSpeciesPinned(EvenniaTest):
    """
    The report's copy of the causes that are no species is what
    ``characters._cause_of`` answers down every road that names none.
    """

    def test_copy_matches_the_cause_reader(self):
        from typeclasses.characters import _cause_of

        hunger, thirst = self.char1.traits.hunger, self.char1.traits.thirst
        answers = set()
        for at_floor in ((), (hunger,), (thirst,), (hunger, thirst)):
            for trait in (hunger, thirst):
                trait.current = trait.max
            for trait in at_floor:
                trait.current = trait.min
            answers.add(_cause_of("survival", self.char1))
        answers.add(_cause_of("wound", self.char1))
        answers.add(_cause_of(None, self.char1))
        answers.add(_cause_of(self.char1, self.char1))
        self.assertEqual(answers, activity_report.NOT_SPECIES)


class TestPairHowPinned(TestCase):
    """
    The report's ``PAIR_HOW`` is the door's words and the alarm's (PJ-T2's
    STOPP 0): a new word the door is given fails here before it falls
    outside the pair unseen (PJD16). Pressured by PJM5 and PJM6.
    """

    def test_copy_matches_the_creatures_words(self):
        from world import creature_wounds  # Django is configured under `evennia test`

        self.assertEqual(activity_report.PAIR_HOW,
                         creature_wounds.DOOR_HOWS | {creature_wounds.HOW_WOUNDS})


class TestKindsPinned(TestCase):
    """The report's copy of ``KINDS`` is the log's. Pressured by LM-R6."""

    def test_copy_matches_activity_log(self):
        from world import activity_log  # Django is configured under `evennia test`

        self.assertEqual(activity_report.KINDS, activity_log.KINDS)


class TestStandalone(_FileTest):
    """
    The report runs as ``python -m`` on a bare interpreter and loads neither
    Django nor Evennia. Pressured by LM-R7 (KINDS imported from activity_log).
    """

    def _run(self, *args, code=None):
        env = {k: v for k, v in os.environ.items() if k != "DJANGO_SETTINGS_MODULE"}
        cmd = [sys.executable, "-m", "world.activity_report", *args]
        if code is not None:
            cmd = [sys.executable, "-c", code, *args]
        return subprocess.run(
            cmd, cwd=ROOT, env=env, capture_output=True, text=True, timeout=60
        )

    def test_import_loads_no_framework(self):
        code = (
            "import sys; sys.path.insert(0, '.')\n"
            "from world import activity_report\n"
            "activity_report.main([sys.argv[1], '--json'])\n"
            "leaked = sorted({m.split('.')[0] for m in sys.modules} & {'django', 'evennia'})\n"
            "print('LEAKED', leaked, file=sys.stderr)\n"
        )
        result = self._run(self.path, code=code)
        self.assertIn("LEAKED []", result.stderr, result.stderr)

    def test_module_run_prints_the_report(self):
        result = self._run(self.path)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("trades: 4 priced · 1 mixed", result.stdout)

    def test_json_switch(self):
        result = self._run(self.path, "--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout), self.agg)

    def test_missing_file_exits_one(self):
        result = self._run(self.path + ".nope")
        self.assertEqual(result.returncode, 1)
        self.assertIn("cannot read", result.stderr)

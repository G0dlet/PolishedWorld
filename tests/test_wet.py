"""
Rain and snow wet a body, and a roof, a fire and fair weather dry it. Wet,
Task WT-T1 (docs/PolishedWorld_Wet_Decomposition.md, WTD1, WTD2, WTD7, WTD8,
WTD11). A hood keeps half of it off: Task WT-T2 (WTD4). Wet clothes warm less:
Task WT-T3 (WTD3, OQ-WT1). The body is told: Task WT-T4 (WTD6). Others see it:
Task WT-T5 (WTD9). The survival panel says it: Task WT-T6 (WTD10).

WHY THIS MODULE EXISTS
----------------------
Rain fell on a third of the spring and did nothing to the one who stood in it.
`world/wet.py` is the one writer of `db.wet`, stepped by the survival tick, and
`status` says the word.

WHAT EACH TEST PUTS PRESSURE ON
-------------------------------
- Each cell of WTD2's table, typed and not read from the module; every weather
  of the game has a row, so a new one is a choice and not a silent nothing.
- What comes before what: the rain before a thing that warms in the open, and
  a fire's rate in place of the roof's, never the two together.
- Cold ash dries nothing of its own; a room pinned cold under a roof dries.
- Both ends: twelve is the most, dry leaves no Attribute, and a dry body in
  fair weather is not written to.
- The words at each side of each bound, and that `advance` tells when the word
  moved and not when only the number did.
- Who is left alone: nowhere, in the creation menu, and one with no session. A
  character from before the menu (`chargen_complete` None) is not.
- The tick changes the wet last: nothing of it is there when the stress is
  reckoned or the conditions are applied, and all of it when the warnings are.
  The stress is reckoned once more if the word moved, and only then: the cold's
  own line comes in the same tick, and what it costs at the next (WTD7).
- A death leaves the body dry, also one that comes in the tick, in the rain.
- A hood and a straw hat, as they are spawned, halve what falls and not what
  dries; no other garment does. One carried, or worn to nothing, does nothing,
  and two together are no better than one.
- What wet takes from the clothes: the decomposition's fourth table, typed and
  not computed; the six garments that can be made; armour as cloth is. The
  condition and the wet go into one sum, which is rounded once.
- A body that wears nothing that warms is a step colder when it is soaked, and
  not before (OQ-WT1). One worn garment, however poor, keeps that step off.
- The lines, typed and not read from the module: one for each worse word, once;
  an easing silent; one when dry, for a body that was wet to its own knowledge.
- One who logs in wet is told in the rain, where the number may stand still at
  its end, and not while it dries: the lines say that the wet gets in.
- The wet's line stands before the cold's that it brings, and after the cold
  that the snow brings by itself, which the tick charges for (WTD7).
- A death is silent about the wet, then and at the next tick; nothing is said
  in the creation menu, at a step or as a garment goes on.
- The row in `status`: under *Warmth*, only when the body is not dry, with no
  digit; the reading writes nothing. What stands in its parenthesis is true: the
  clothes warm less than they would dry, by the rounded sum, or the skin is bare.
- The survival panel's word is the one `status` prints, *damp* too, and null for
  a dry body; the reading writes nothing. The tick's frame has the word the tick
  came to, and the frame of a death has none.
- A look, typed: a sentence at *wet* and at *soaked* and none at *damp*, to
  another and to oneself, after the clothes and before the cold.
- The short description's word, after a wound's and before tiredness's; the
  build is still what the length drops first.
- The room's panel hears of it once, when what others see moves: not at *damp*,
  not while the word stands still, and once for two who get wet together. What
  it reads is the new text, though a line has just been made with the old one.
- So does the room where one wakes from death: neither the wet nor the wound it
  died of is still in its name.
- A statue is still named by the wet its owner left with, and its look has no
  sentence of it (WTD11).

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_wet
"""

import json
from unittest import mock

from evennia import create_object
from evennia.utils.ansi import strip_ansi
from evennia.utils.test_resources import EvenniaCommandTest, EvenniaTest

from commands.character_commands import CmdStatus
from tests.names_fixture import describe
from tests.test_client_state import ReactorMixin, _awake, _sent
from tests.test_fire import FireMixin
from typeclasses import fire as fires
from typeclasses.clothing import ClothingWithBuffs
from world import client_state, prototypes, survival_ticker, thermal, weather, wet, wounds

START = 6       # the middle of the scale, so that no cell meets an end but -8

OUTDOORS = {"raining": 10, "snowing": 8, "clear": 2, "foggy": 4}
STEPS = (0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3)
# The decomposition's section 4, 4, by worn warmth when dry, 0 to 6; the first
# column's *soaked* in the temperate rows is OQ-WT1's. DASH is comfort.
DASH = "comfortable"
WARMTH = {
    "cold": {
        0: ("very cold", "very cold", "cold", "chilly", DASH, DASH, DASH),
        4: ("very cold", "very cold", "cold", "cold", "chilly", DASH, DASH),
        8: ("very cold", "very cold", "very cold", "cold", "cold", "cold", "chilly"),
        12: ("very cold", "very cold", "very cold", "very cold", "very cold", "very cold",
             "cold"),
    },
    "temperate": {
        0: ("chilly", DASH, DASH, DASH, DASH, "warm", "hot"),
        4: ("chilly", DASH, DASH, DASH, DASH, DASH, DASH),
        8: ("chilly", "chilly", DASH, DASH, DASH, DASH, DASH),
        12: ("cold", "chilly", "chilly", DASH, DASH, DASH, DASH),
    },
}
WARDROBE = ("hood", "linen_shirt", "reversible_clothes", "robe", "breeches", "leather_boots")

DAMP = "Water trickles down the back of your neck."
WET = "The wet has got through at your shoulders and your knees."
SOAKED = "You are soaked to the skin."
DRY = "You are dry again."
LINES = (DAMP, WET, SOAKED, DRY)
CHILLY = "Gooseflesh rises on your arms."
COLD = "The cold has found its way in, and you hunch against it."
COLD_GONE = "The cold lets go of you."

LESS = " (your clothes warm you less)"
BARE = " (it chills your bare skin)"

WORDS = {0: None, 1: "damp", 4: "damp", 5: "wet", 8: "wet", 9: "soaked", 12: "soaked"}


class _Wet(FireMixin):
    """char1 stands in the summer field under a clear sky; the cellar is room2."""

    def after(self, points=START, ticks=1):
        """What `db.wet` holds after `ticks` steps from `points`."""
        self.char1.db.wet = points
        for _ in range(ticks):
            wet.advance(self.char1)
        return self.char1.db.wet

    def wears(self, *protos):
        """char1 puts on each of `protos`; the last one."""
        for garment in self.give(*protos):
            self.assertTrue(garment.wear(self.char1, True, quiet=True))
        return garment

    def garment(self, warmth, condition=100):
        """char1 wears a piece of `warmth`."""
        piece = create_object(ClothingWithBuffs, key="piece", location=self.char1)
        piece.db.warmth, piece.db.condition, piece.db.worn = warmth, condition, True
        return piece

    def has_wet(self, char=None):
        return (char or self.char1).attributes.has("wet")


class TestTheRates(_Wet, EvenniaTest):
    def test_outdoors_by_the_weather(self):
        for state, points in OUTDOORS.items():
            self.script.set_weather(state)
            with self.subTest(state=state):
                self.assertEqual(self.after(), points)

    def test_every_weather_has_a_row(self):
        self.assertEqual(set(wet.OUTDOORS), set(weather.WEATHER_STATES))

    def test_under_a_roof_it_dries_in_any_weather(self):
        self.char1.location = self.cellar
        for state in OUTDOORS:
            self.script.set_weather(state)
            with self.subTest(state=state):
                self.assertEqual(self.after(), 2)

    def test_a_fire_dries_in_place_of_the_roof(self):
        self.char1.location = self.cellar
        self.lit()
        self.assertEqual(self.after(points=12), 4)

    def test_a_fire_dries_in_place_of_the_weather(self):
        self.lit()
        self.assertEqual(self.after(points=12), 4)
        self.script.set_weather("foggy")
        self.assertEqual(self.after(points=12), 4)

    def test_ash_dries_nothing(self):
        fire = self.lit()
        fires.burn_by(fire, 5)
        self.script.set_weather("foggy")
        self.assertEqual(self.after(), 4)

    def test_rain_falls_on_one_who_stands_by_what_warms(self):
        hearth = create_object("typeclasses.objects.Object", key="hearth", location=self.field)
        hearth.radiant_warmth = lambda: 3
        self.assertEqual(self.after(points=12), 4)              # receipt
        self.script.set_weather("raining")
        self.assertEqual(self.after(), 10)

    def test_a_cold_room_under_a_roof_dries(self):
        self.cellar.db.thermal_regime = "cold"
        self.char1.location = self.cellar
        self.assertEqual(self.after(), 2)


class TestTheHood(_Wet, EvenniaTest):
    """WTD4. Bareheaded, START becomes 10 in rain and 8 in snow."""

    def test_a_hood_halves_what_falls(self):
        self.wears("hood")
        for state, points in (("raining", 8), ("snowing", 7)):
            self.script.set_weather(state)
            with self.subTest(state=state):
                self.assertEqual(self.after(), points)

    def test_so_does_a_straw_hat(self):
        self.wears("straw_hat")
        for state, points in (("raining", 8), ("snowing", 7)):
            self.script.set_weather(state)
            with self.subTest(state=state):
                self.assertEqual(self.after(), points)

    def test_the_words_come_later_under_a_hood(self):
        self.script.set_weather("raining")
        self.wears("hood")
        self.char1.db.wet = 0
        steps = []
        for _ in range(6):
            wet.advance(self.char1)
            steps.append(wet.step_of(self.char1))
        self.assertEqual(steps, [1, 1, 2, 2, 3, 3])

    def test_a_hood_in_the_pack_keeps_nothing_off(self):
        self.script.set_weather("raining")
        hood, = self.give("hood")
        self.assertEqual(self.after(), 10)
        hood.wear(self.char1, True, quiet=True)
        self.assertEqual(self.after(), 8)                       # receipt
        hood.remove(self.char1, quiet=True)
        self.assertEqual(self.after(), 10)

    def test_a_hood_worn_to_nothing_keeps_nothing_off(self):
        self.script.set_weather("raining")
        hood = self.wears("hood")
        for condition, points in ((1, 8), (0, 10)):
            hood.db.condition = condition
            with self.subTest(condition=condition):
                self.assertEqual(self.after(), points)

    def test_two_are_no_better_than_one(self):
        # The `wear` command allows one hat; the reading does not lean on it.
        self.script.set_weather("raining")
        self.wears("hood", "straw_hat")
        self.assertEqual(self.after(), 8)

    def test_other_clothes_keep_nothing_off(self):
        self.script.set_weather("raining")
        self.wears("robe", "leather_boots")
        self.assertEqual(self.after(), 10)
        plain = create_object("evennia.contrib.game_systems.clothing.clothing.ContribClothing",
                              key="rag", location=self.char1)
        plain.db.worn = True                    # has neither Attribute
        self.assertEqual(self.after(), 10)

    def test_a_garment_with_no_condition_is_whole(self):
        self.script.set_weather("raining")
        plain = create_object("evennia.contrib.game_systems.clothing.clothing.ContribClothing",
                              key="rag", location=self.char1)
        plain.db.worn = True
        plain.db.rain_protection = 1
        self.assertEqual(self.after(), 8)

    def test_only_the_hood_and_the_hat_protect(self):
        protect = {name for name, proto in vars(prototypes).items()
                   if isinstance(proto, dict) and proto.get("rain_protection")}
        self.assertEqual(protect, {"HOOD", "STRAW_HAT"})

    def test_drying_is_not_halved(self):
        self.wears("hood")
        for state, points in (("clear", 2), ("foggy", 4)):
            self.script.set_weather(state)
            with self.subTest(state=state):
                self.assertEqual(self.after(), points)
        self.char1.location = self.cellar
        self.assertEqual(self.after(), 2)
        self.lit()
        self.assertEqual(self.after(points=12), 4)

    def test_the_hood_says_that_it_sheds_rain(self):
        hood, = self.give("hood")
        self.assertIn("rain", hood.db.desc)
        self.assertNotRegex(hood.db.desc, r"\d")


class TestTheClothes(_Wet, EvenniaTest):
    """WTD3: each word takes a quarter of what the clothes warm."""

    def warmth(self, points):
        self.char1.db.wet = points
        return thermal.worn_warmth(self.char1)

    def test_the_whole_table(self):
        piece = self.garment(0)
        for regime, rows in WARMTH.items():
            self.field.db.thermal_regime = regime
            for points, words in rows.items():
                self.char1.db.wet = points
                for worn, word in enumerate(words):
                    piece.db.warmth = worn
                    with self.subTest(regime=regime, points=points, worn=worn):
                        self.assertEqual(thermal.comfort_of(self.char1).word, word)

    def test_the_wardrobe(self):
        self.wears(*WARDROBE)
        self.assertEqual([self.warmth(points) for points in (0, 4, 8, 12)], [6, 4, 3, 2])

    def test_armour_as_cloth(self):
        self.wears("linen_cuirass", "bone_armour")
        self.assertEqual([self.warmth(points) for points in (0, 4, 8, 12)], [2, 2, 1, 0])

    def test_condition_and_wet_are_rounded_once(self):
        piece = self.garment(4, condition=65)           # 2.6 when dry
        self.assertEqual(self.warmth(0), 3)
        self.assertEqual(self.warmth(8), 1)             # 1.3; from 3 it would be 2
        piece.delete()
        self.garment(1, condition=90)
        self.garment(1, condition=90)
        self.assertEqual(self.warmth(8), 1)             # 0.9; one by one it would be 0


class TestTheBareBody(_Wet, EvenniaTest):
    """OQ-WT1: soaked, and nothing worn that warms."""

    def words(self, regime):
        """Dry, damp, wet and soaked in this climate."""
        self.field.db.thermal_regime = regime
        said = []
        for points in (0, 4, 8, 12):
            self.char1.db.wet = points
            said.append(thermal.comfort_of(self.char1).word)
        return said

    def test_soaked_is_a_step_colder_and_no_other_word_is(self):
        self.assertEqual(self.words("temperate"), ["chilly", "chilly", "chilly", "cold"])
        self.assertEqual(self.words("hot"), [DASH, DASH, DASH, "chilly"])
        self.assertEqual(self.words("cold"), ["very cold"] * 4)
        self.assertEqual(thermal.comfort_of(self.char1).stacks, 5)

    def test_what_does_not_warm_is_no_dress(self):
        self.wears("straw_hat")
        self.garment(2, condition=0)
        self.assertEqual(self.words("temperate"), ["chilly", "chilly", "chilly", "cold"])

    def test_one_poor_garment_keeps_the_step_off(self):
        self.garment(1, condition=10)
        self.assertEqual(self.words("temperate"), ["chilly"] * 4)

    def test_a_fire_takes_it_too(self):
        self.char1.db.wet = 12
        self.lit()
        self.field.db.thermal_regime = "temperate"
        self.assertEqual(thermal.comfort_of(self.char1).word, DASH)


class TestTheEnds(_Wet, EvenniaTest):
    def test_twelve_is_the_most(self):
        self.script.set_weather("raining")
        self.assertEqual(self.after(points=0, ticks=3), 12)
        self.assertEqual(self.after(points=11), 12)
        self.assertEqual(self.after(points=12), 12)

    def test_dry_leaves_nothing_behind(self):
        for points in (4, 3):
            self.after(points=points)
            with self.subTest(points=points):
                self.assertFalse(self.has_wet())

    def test_a_dry_body_in_fair_weather_is_not_written_to(self):
        with mock.patch.object(self.char1.attributes, "add") as add, \
                mock.patch.object(self.char1.attributes, "remove") as remove:
            self.assertFalse(wet.advance(self.char1))
        add.assert_not_called()
        remove.assert_not_called()


class TestTheWords(_Wet, EvenniaTest):
    def test_each_bound(self):
        for points, word in WORDS.items():
            self.char1.db.wet = points
            with self.subTest(points=points):
                self.assertEqual(wet.word_of(self.char1), word)

    def test_the_steps(self):
        for points, step in enumerate(STEPS):
            self.char1.db.wet = points
            with self.subTest(points=points):
                self.assertEqual(wet.step_of(self.char1), step)

    def test_never_wetted_is_dry(self):
        self.assertFalse(self.has_wet())
        self.assertEqual((wet.step_of(self.char1), wet.word_of(self.char1)), (0, None))

    def test_it_tells_when_the_word_moved(self):
        self.script.set_weather("snowing")
        told = [wet.advance(self.char1) for _ in range(7)]
        # 2 and 4 are damp, 6 and 8 wet, 10 and 12 soaked, and then the end.
        self.assertEqual(told, [True, False, True, False, True, False, False])
        self.script.set_weather("clear")
        self.assertEqual([wet.advance(self.char1) for _ in range(4)],
                         [True, True, True, False])


class TestWhoIsLeftAlone(_Wet, EvenniaTest):
    def setUp(self):
        super().setUp()
        self.script.set_weather("raining")

    def test_nowhere(self):
        self.char1.db_location = None
        self.assertFalse(wet.advance(self.char1))
        self.assertFalse(self.has_wet())

    def test_one_in_the_creation_menu(self):
        self.char1.db.chargen_complete = False
        self.assertFalse(wet.advance(self.char1))
        self.assertFalse(self.has_wet())
        for made in (True, None):       # None: from before the menu
            self.char1.db.chargen_complete = made
            self.assertEqual(self.after(points=0), 4)

    def test_one_without_a_session(self):
        self.char2.location = self.field
        self.char2.db.wet = 6
        with mock.patch.object(survival_ticker, "SESSION_HANDLER") as handler:
            handler.get_sessions.return_value = [self.session]
            survival_ticker.deplete_all_survival_traits()
        self.assertEqual(self.char1.db.wet, 4)                  # receipt
        self.assertEqual(self.char2.db.wet, 6)


class TestTheTick(_Wet, EvenniaTest):
    def test_a_tick_in_the_rain_wets(self):
        self.script.set_weather("raining")
        survival_ticker._deplete_character(self.char1)
        self.assertEqual(self.char1.db.wet, 4)

    def test_the_wet_moves_after_the_drains_and_before_the_warnings(self):
        self.script.set_weather("raining")
        seen = []

        def spy(name):
            real = getattr(survival_ticker, name)

            def ask(char, *args):
                seen.append((name, char.db.wet))
                return real(char, *args)
            return mock.patch.object(survival_ticker, name, side_effect=ask)

        with spy("apply_thermal_stress"), spy("_apply_survival_conditions"), \
                spy("_check_survival_warnings"):
            survival_ticker._deplete_character(self.char1)
        self.assertEqual(seen, [("apply_thermal_stress", None),
                                ("_apply_survival_conditions", None),
                                ("apply_thermal_stress", 4),
                                ("_check_survival_warnings", 4)])

    def test_the_stress_is_reckoned_again_only_when_the_word_moved(self):
        self.script.set_weather("snowing")              # 2 and 4 are damp, 6 is wet
        counts = []
        for _ in range(3):
            with mock.patch.object(survival_ticker, "apply_thermal_stress") as apply:
                survival_ticker._deplete_character(self.char1)
            counts.append(apply.call_count)
        self.assertEqual(counts, [2, 1, 2])

    def test_a_new_word_is_told_at_once_and_charged_at_the_next_tick(self):
        self.script.set_weather("snowing")
        self.garment(4)                                 # enough for snow, when dry
        hunger = []
        for _ in range(2):
            self.lines.clear()
            survival_ticker._deplete_character(self.char1)
            hunger.append((self.char1.db.hunger_remainder,
                           "Gooseflesh rises on your arms." in self.lines))
            # What `status` says now is what the next tick takes.
            self.assertEqual(thermal.comfort_of(self.char1).stacks, 1)
            self.assertEqual(self.char1.buffs.get("cold_stress").stacks, 1)
        self.assertEqual(hunger, [(None, True), (0.08, False)])

    def test_rain_lets_the_heat_go_in_the_same_tick(self):
        self.field.db.thermal_regime = "temperate"
        self.script.set_weather("raining")
        self.wears(*WARDROBE[1:])                       # without the hood
        self.garment(1)
        thermal.apply_thermal_stress(self.char1)
        self.assertEqual(thermal.comfort_of(self.char1).word, "hot")    # receipt
        self.lines.clear()
        survival_ticker._deplete_character(self.char1)
        self.assertIn("The heat lets go of you.", self.lines)


class _Told(_Wet):
    def told(self, ticks=1, state=None):
        """What char1 hears at each of `ticks` steps, under this weather."""
        if state:
            self.script.set_weather(state)
        said = []
        for _ in range(ticks):
            self.lines.clear()
            wet.advance(self.char1)
            said.append(list(self.lines))
        return said

    def tick(self):
        """What char1 hears of a whole survival tick."""
        self.lines.clear()
        survival_ticker._deplete_character(self.char1)
        return list(self.lines)

    def of_wet(self):
        return [line for line in self.lines if line in LINES]


class TestTheLines(_Told, EvenniaTest):
    """WTD6."""

    def test_each_worse_word_is_told_once(self):
        self.assertEqual(self.told(4, "raining"), [[DAMP], [WET], [SOAKED], []])

    def test_and_not_when_only_the_number_moves(self):
        self.assertEqual(self.told(7, "snowing"), [[DAMP], [], [WET], [], [SOAKED], [], []])

    def test_an_easing_is_silent_and_dry_is_told_once(self):
        self.told(3, "raining")
        self.assertEqual(self.told(4, "clear"), [[], [], [DRY], []])

    def test_a_new_fall_after_an_easing_is_told(self):
        self.told(3, "raining")
        self.told(1, "clear")
        self.assertEqual(self.told(1, "raining"), [[SOAKED]])

    def test_a_body_that_was_dry_is_not_dry_again(self):
        self.assertEqual(self.told(2, "clear"), [[], []])

    def test_worse_is_yellow_and_over_is_green(self):
        self.told(1, "raining")
        self.told(1, "clear")
        said = [call.kwargs.get("text") or call.args[0]
                for call in self.char1.msg.call_args_list if call.args or "text" in call.kwargs]
        self.assertIn(f"|y{DAMP}|n", said)
        self.assertIn(f"|g{DRY}|n", said)


class TestTheLinesAfterALogin(_Told, EvenniaTest):
    """`ndb.wet_told` is empty, as a reload leaves it, but in the last test."""

    def test_in_the_rain_it_is_told_though_the_number_stands_still(self):
        self.char1.db.wet = 12
        self.assertEqual(self.told(2, "raining"), [[SOAKED], []])

    def test_the_last_word_alone(self):
        self.char1.db.wet = 5
        self.assertEqual(self.told(1, "raining"), [[SOAKED]])

    def test_one_that_dries_hears_only_that_it_is_over(self):
        self.char1.db.wet = 12
        self.assertEqual(self.told(4, "clear"), [[], [], [DRY], []])

    def test_what_dries_at_once_has_no_line(self):
        self.char1.db.wet = 4
        self.assertEqual(self.told(2, "clear"), [[], []])

    def test_a_login_tells_anew(self):
        self.told(3, "raining")
        self.account.unpuppet_object(self.session)
        self.account.puppet_object(self.session, self.char1)
        self.assertEqual(self.told(2), [[SOAKED], []])


class TestWhereItIsTold(_Told, EvenniaTest):
    def test_the_wet_before_the_cold_it_brings(self):
        self.field.db.thermal_regime = "cold"
        self.garment(4)                                 # enough, when dry
        self.script.set_weather("raining")
        self.assertEqual(self.tick(), [DAMP, CHILLY])
        self.script.set_weather("clear")
        self.assertEqual(self.tick(), [DRY, COLD_GONE])

    def test_the_cold_of_the_snow_itself_before_the_wet(self):
        self.garment(3)
        self.tick()
        self.script.set_weather("snowing")
        self.assertEqual(self.tick(), [CHILLY, DAMP, COLD])

    def test_not_at_a_step_nor_as_a_garment_goes_on(self):
        self.script.set_weather("raining")
        self.char1.db.wet = 12
        self.lines.clear()
        self.char1.move_to(self.cellar)
        self.char1.move_to(self.field)
        self.wears("hood")
        self.assertEqual(self.of_wet(), [])
        self.assertEqual(self.told(), [[SOAKED]])               # receipt

    def test_one_in_the_creation_menu_is_told_when_made(self):
        self.char1.db.chargen_complete = False
        self.assertEqual(self.told(1, "raining"), [[]])
        self.char1.db.chargen_complete = True
        self.assertEqual(self.told(), [[DAMP]])


class TestADeath(_Told, EvenniaTest):
    def setUp(self):
        super().setUp()
        self.char1.db.respawn_location = self.cellar
        self.script.set_weather("raining")

    def test_a_death_leaves_the_body_dry(self):
        self.char1.db.wet = 12
        self.char1.at_character_death()
        self.assertIs(self.char1.location, self.cellar)         # receipt
        self.assertFalse(self.has_wet())

    def test_and_says_nothing_of_it(self):
        self.assertEqual(self.told(3)[-1], [SOAKED])            # receipt
        self.lines.clear()
        self.char1.at_character_death()
        self.assertTrue(any("You have died" in line for line in self.lines))    # receipt
        self.assertEqual(self.of_wet(), [])
        self.tick()
        self.assertEqual(self.of_wet(), [])
        self.char1.location = self.field
        self.assertEqual(self.told(), [[DAMP]])                 # and starts from dry

    def test_so_does_one_in_the_tick(self):
        self.told(3)
        self.assertEqual(self.char1.db.wet, 12)                 # receipt
        real = survival_ticker._apply_survival_conditions

        def dies(char):
            real(char)
            char.at_character_death()

        with mock.patch.object(survival_ticker, "_apply_survival_conditions", side_effect=dies):
            self.tick()
        self.assertIs(self.char1.location, self.cellar)         # receipt
        self.assertFalse(self.has_wet())
        self.assertEqual(self.of_wet(), [])


class TestStatus(_Wet, EvenniaCommandTest):
    def rows(self, points):
        if points:
            self.char1.db.wet = points
        out = self.call(CmdStatus(), "", caller=self.char1)
        return [row.rstrip() for row in out.splitlines()]

    def test_each_word_has_its_row_under_warmth(self):
        for points, word in ((1, "damp"), (8, "wet"), (9, "soaked" + BARE)):
            rows = self.rows(points)
            warmth = next(i for i, row in enumerate(rows) if "Warmth:" in row)
            with self.subTest(points=points):
                self.assertEqual(rows[warmth + 1].strip(), f"Wet:     {word}")
                self.assertEqual(self.char1.db.wet, points)     # read, not written

    def wet_row(self, points):
        return next(row.strip() for row in self.rows(points) if "Wet:" in row)

    def said(self):
        """The row at damp, wet and soaked."""
        return [self.wet_row(points) for points in (4, 8, 12)]

    def test_clothes_that_warm_less_say_so(self):
        self.wears(*WARDROBE)
        said = self.said()
        self.assertEqual(said, [f"Wet:     {word}{LESS}" for word in ("damp", "wet", "soaked")])
        self.assertNotRegex(" ".join(said), r"\d")

    def test_and_only_when_they_do(self):
        # Damp takes a quarter of one, which is still one when it is rounded.
        self.garment(1)
        self.assertEqual(self.said(), ["Wet:     damp", f"Wet:     wet{LESS}",
                                       f"Wet:     soaked{LESS}"])

    def test_a_garment_too_worn_to_warm_has_nothing_to_lose(self):
        self.garment(1, condition=10)
        self.assertEqual(self.said(), ["Wet:     damp", "Wet:     wet", "Wet:     soaked"])

    def test_a_straw_hat_alone_is_bare_skin(self):
        self.wears("straw_hat")
        self.assertEqual(self.said(), ["Wet:     damp", "Wet:     wet", f"Wet:     soaked{BARE}"])

    def test_a_dry_body_has_no_row(self):
        rows = self.rows(0)
        self.assertTrue(any("Warmth:" in row for row in rows))  # receipt
        self.assertFalse(any("Wet:" in row for row in rows))
        self.assertFalse(self.has_wet())


class TestThePanel(ReactorMixin, _Told, EvenniaCommandTest):
    """WTD10. The page's side is in tests/js/test_pw_survival.js."""

    def frames(self, act):
        """What `wet` is in each `survival` frame char1's browser gets for `act`."""
        self.reactor.run()
        with mock.patch.object(self.session, "data_out") as spy:
            act()
            self.reactor.run()
        return [payload[0][0]["wet"] for domain, payload in _sent(spy) if domain == "survival"]

    def test_it_is_the_word_status_prints(self):
        for points, word in WORDS.items():
            if points:
                self.char1.db.wet = points
            with self.subTest(points=points):
                snap = client_state.survival_snapshot(self.char1)
                self.assertEqual(snap["wet"], word)
                self.assertEqual(json.loads(json.dumps(snap)), snap)
                self.assertEqual(self.char1.db.wet, points or None)     # read, not written
                rows = self.call(CmdStatus(), "", caller=self.char1).splitlines()
                said = [row.split("Wet:")[1].split("(")[0].strip() for row in rows if "Wet:" in row]
                self.assertEqual(said, [word] if word else [])

    def test_the_tick_tells_the_word_it_came_to(self):
        self.script.set_weather("raining")
        self.assertEqual([self.frames(self.tick) for _ in range(3)],
                         [["damp"], ["wet"], ["soaked"]])
        self.script.set_weather("clear")
        self.assertEqual([self.frames(self.tick) for _ in range(3)],
                         [["wet"], ["damp"], [None]])

    def test_a_death_tells_that_it_is_dry(self):
        self.char1.db.wet = 12
        self.char1.db.respawn_location = self.cellar
        got = self.frames(self.char1.at_character_death)
        self.assertIs(self.char1.location, self.cellar)         # receipt
        self.assertEqual(got, [None])


class _Seen(_Wet):
    """char1 is a lean, grey-eyed woman with nothing on; char2 stands by."""

    def setUp(self):
        super().setUp()
        describe(self.char1, self.char2)
        self.char1.stats.siz.base = 11
        self.char1.traits.fatigue.current = 100
        self.appears(self.char1)

    def appears(self, char, sex="female"):
        char.db.appearance = {"sex": sex, "age": "adult", "feature": "grey-eyed"}
        char.sdesc.forget()

    def name(self, points):
        """char1's short description at `points`, composed now."""
        self.char1.db.wet = points
        self.char1.sdesc.forget()
        return self.char1.sdesc.get()


class TestALook(_Seen, EvenniaTest):
    """WTD9."""

    def look(self, points, looker=None, regime="temperate"):
        """The last line of a look at char1, which is what the body shows."""
        self.field.db.thermal_regime = regime
        self.char1.db.wet = points
        shown = self.char1.return_appearance(looker or self.char2)
        return strip_ansi(shown).splitlines()[-1]

    def test_wet_and_soaked_and_not_damp(self):
        for points, text in (
            (0, "She is wearing nothing."),
            (4, "She is wearing nothing."),
            (5, "She is wearing nothing. She is wet."),
            (8, "She is wearing nothing. She is wet."),
            (9, "She is wearing nothing. She is soaked to the skin."),
        ):
            with self.subTest(points=points):
                self.assertEqual(self.look(points), text)

    def test_ones_own_look(self):
        for points, text in (
            (4, "You are wearing nothing."),
            (8, "You are wearing nothing. You are wet."),
            (12, "You are wearing nothing. You are soaked to the skin."),
        ):
            with self.subTest(points=points):
                self.assertEqual(self.look(points, self.char1), text)

    def test_they_are(self):
        self.appears(self.char1, sex="unstated")
        self.assertEqual(self.look(8), "They are wearing nothing. They are wet.")

    def test_after_the_clothes_and_before_the_cold(self):
        self.assertEqual(self.look(12, regime="cold"),
                         "She is wearing nothing. She is soaked to the skin. "
                         "She is shivering, blue about the lips.")


class TestTheShortDescription(_Seen, EvenniaTest):
    """WTD9."""

    def test_wet_and_soaked_and_not_damp(self):
        for points, text in (
            (0, "a lean, grey-eyed woman"),
            (4, "a lean, grey-eyed woman"),
            (5, "a wet, lean, grey-eyed woman"),
            (12, "a soaked, lean, grey-eyed woman"),
        ):
            with self.subTest(points=points):
                self.assertEqual(self.name(points), text)

    def test_a_wound_before_it_and_tiredness_after(self):
        self.char1.traits.fatigue.current = 10
        self.assertEqual(self.name(4), "a haggard, lean, grey-eyed woman")      # receipt
        self.assertEqual(self.name(8), "a wet, lean, grey-eyed woman")
        self.char1.db.wound_states = {"right_arm": wounds.DISABLED}
        self.assertEqual(self.name(12), "a wounded, lean, grey-eyed woman")

    def test_the_build_is_still_dropped_first(self):
        cloak = self.garment(0)
        cloak.db.clothing_type, cloak.db.look_word = "fullbody", "cloaked"
        self.char1.stats.siz.base = 16
        self.assertEqual(self.name(0), "a cloaked, heavyset, grey-eyed woman")  # receipt
        self.assertEqual(self.name(12), "a soaked, cloaked, grey-eyed woman")


class TestAStatue(_Seen, EvenniaTest):
    def test_it_keeps_the_word_and_says_no_more(self):
        self.appears(self.char2)
        self.char2.stats.siz.base = 11
        self.char2.db.wet = 12
        self.assertTrue(self.char2.is_statue)                   # receipt
        text = strip_ansi(self.char2.return_appearance(self.char1))
        self.assertEqual(text.splitlines()[0],
                         "A weathered stone statue depicting a soaked, lean, grey-eyed woman.")
        self.assertNotIn("to the skin", text)


class TestTheRoom(ReactorMixin, _Seen, EvenniaTest):
    """What another's panel is sent, built when it is sent."""

    def frames(self, act, viewer):
        """
        The names in each `room` frame that `viewer` is sent for `act`, when
        char1's short description has just been read.
        """
        frames = []

        def spy(obj, *domains, **kwargs):
            if obj == viewer and "room" in domains:
                entries = client_state.room_snapshot(obj.location, obj)["characters"]
                frames.append([entry["name"] for entry in entries])

        with _awake(viewer, mock.Mock()):
            self.char1.sdesc.get()
            with mock.patch.object(client_state, "push", side_effect=spy):
                act()
                self.reactor.run()
        return frames

    def step(self, state):
        self.script.set_weather(state)
        return self.frames(lambda: wet.advance(self.char1), self.char2)

    def test_once_when_what_is_seen_moves(self):
        dry, wetted = "A lean, grey-eyed woman", "A wet, lean, grey-eyed woman"
        soaked = "A soaked, lean, grey-eyed woman"
        for state, points, frames in (
            ("raining", 4, []),                 # damp is not seen
            ("raining", 8, [[wetted]]),
            ("raining", 12, [[soaked]]),
            ("raining", 12, []),                # it stands still at its end
            ("clear", 8, [[wetted]]),
            ("clear", 4, [[dry]]),
            ("clear", None, []),
        ):
            with self.subTest(state=state, points=points):
                self.assertEqual(self.step(state), frames)
                self.assertEqual(self.char1.db.wet, points)     # receipt

    def test_once_for_two_who_get_wet_together(self):
        self.script.set_weather("raining")
        self.char1.db.wet = self.char2.db.wet = 4

        def both():
            wet.advance(self.char1)
            wet.advance(self.char2)

        self.assertEqual(self.frames(both, self.char2), [["A wet, lean, grey-eyed woman"]])

    def test_one_who_wakes_from_death_has_left_it_behind(self):
        waker = create_object(self.character_typeclass, key="Char3", location=self.cellar)
        self.reactor.run()
        self.char1.db.respawn_location = self.cellar
        for word, state in (("soaked", {"wet": 12}),
                            ("bleeding", {"wound_clocks": {"left_leg": 9e12}})):
            self.char1.location = self.field
            for key, value in state.items():
                self.char1.attributes.add(key, value)
            self.char1.sdesc.forget()
            with self.subTest(word=word):
                self.assertEqual(self.char1.sdesc.get(),        # receipt
                                 f"a {word}, lean, grey-eyed woman")
                self.assertEqual(self.frames(self.char1.at_character_death, waker),
                                 [["A lean, grey-eyed woman"]])

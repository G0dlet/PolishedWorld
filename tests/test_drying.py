"""
Dried meat (Food Decomposition FO-T9; FOD5 as amended at FO-T9's STOPP 0,
Adam, 2026-12-23: twelve drying hours and not twenty-four, and the racks read
at the weather's own wake too).

A raw piece on a rack is dried when the drying counter has gone twelve hours
since it was hung, unless it had gone off by then. No ticker: the change is
made at a reading -- a look at the rack, a `get ... from` it, or the wake of
the weather script, every two game hours.

The clock is pinned as in `tests/test_drying_rack.py` (`RackMixin`), with the
season set to spring where the numbers are easiest: rot and drying both run
at 1 in clear weather, 1 and 1/2 in fog, 1.5 and 0 in rain. In play a piece is
moved along with `drying_rack.dry_by`; one test here holds it to the clock.

- TestTwelveDryingHours -- done at twelve and not at eleven, in clear, in fog
  and in summer; rain only delays (FOM37: the exposed counter; FOM61: 24).
- TestAPieceThatWentOffFirst -- a wet spell takes it past off before it is
  dry, and it is never dried (FOM35).
- TestALateReading -- hours past dry do not count against it (FOM62).
- TestTheWeathersWake -- a rack no one looks at (FOM63); it ends nothing; a
  fault in one rack is logged and the others and the weather go on.
- TestEachPieceOnItsOwn -- two hung five hours apart (FOM38).
- TestTheDriedPiece -- fresh, with none of the raw one's hours (FOM36), and a
  month from turning; the raw piece gone, the place on the rack kept.
- TestTheDriedFish -- the eight species, one dried form (Fishing FI-T9): the
  fill follows the raw one's size (FIM53), it is born fresh whatever the harm,
  and its look says the size and not the harm.
- TestTakenInTheSameCommand -- `get dried from rack` when nobody has looked
  (FOM39).
- TestTheRacksLook -- how far each has come, what the weather does, what has
  rotted away (FOM64: the look that ends it without a word).
- TestTheLogLine -- `craft`, by who hung it, wherever they are now (FOM65).
- TestAFaultInTheMaking -- the raw piece is still there, and no half-made
  dried one is left (FIM55).
"""

from unittest import mock

from evennia.objects.models import ObjectDB
from evennia.prototypes.spawner import spawn
from evennia.utils.ansi import strip_ansi
from evennia.utils.test_resources import EvenniaCommandTest, EvenniaTest

from commands.consumption_commands import CmdEat
from tests.test_activity_log import ActivityLogMixin
from tests.test_drying_rack import FISH, MEATS, RackMixin
from tests.test_fish import a_catch
from typeclasses import drying_rack
from world import decay, fishing


class DryMixin(RackMixin):
    def setUp(self):
        super().setUp()
        self.season = "spring"

    def hang(self, hours=0, proto="deer_meat"):
        piece = self.piece(hours, proto)
        piece.move_to(self.rack, quiet=True)
        return piece

    def look(self):
        """The rack's look below its description, line for line."""
        text = strip_ansi(self.rack.return_appearance(self.char1))
        lines = [line for line in text.splitlines() if line.strip()]
        return [line for line in lines if not line.startswith(("drying rack", "A rough frame"))]

    def keys(self):
        return sorted(thing.key for thing in self.rack.contents)

    def assertDry(self, count=1):
        self.look()
        self.assertEqual(self.keys(), ["dried venison"] * count)

    def assertRaw(self):
        self.look()
        self.assertEqual(self.keys(), ["raw venison"])

    def wake(self, weather=None):
        """The weather script's wake, rolling `weather` or no change."""
        roll = weather or self.script.db.current_weather
        with mock.patch("world.weather.roll_weather", return_value=roll):
            self.script.at_repeat()


class TestTwelveDryingHours(DryMixin, EvenniaTest):
    def test_clear_weather_in_spring(self):
        self.hang()
        self.at_hour(11.9)
        self.assertRaw()
        self.at_hour(12)
        self.assertDry()

    def test_fog_takes_twice_as_long(self):
        self.script.set_weather("foggy")
        self.hang()
        self.at_hour(23.9)
        self.assertRaw()
        self.at_hour(24)
        self.assertDry()

    def test_summer_takes_half(self):
        self.season = "summer"
        self.script.set_weather("clear")
        self.hang()
        self.at_hour(5.9)
        self.assertRaw()
        self.at_hour(6)
        self.assertDry()

    def test_rain_only_delays_it(self):
        self.hang()
        self.at_hour(6)
        self.script.set_weather("raining")
        self.at_hour(16)                    # age 21, six drying hours
        self.script.set_weather("clear")
        self.at_hour(21.9)
        self.assertRaw()
        self.at_hour(22)
        self.assertDry()

    def test_a_piece_hung_near_the_end_of_its_fresh_hours(self):
        self.hang(23)
        self.at_hour(12)
        self.assertDry()

    def test_the_protocols_expression_is_twelve_clear_hours(self):
        piece = self.hang()
        drying_rack.dry_by(piece, 11.9)
        self.assertAlmostEqual(piece.age_hours, 11.9)
        self.assertRaw()
        drying_rack.dry_by(piece, 0.1)
        self.assertDry()


class TestAPieceThatWentOffFirst(DryMixin, EvenniaTest):
    def test_it_hangs_and_is_never_dried(self):
        self.script.set_weather("raining")
        self.hang()
        self.at_hour(26)                    # age 39, nothing dried
        self.script.set_weather("clear")
        self.at_hour(36)                    # age 49, ten
        self.assertEqual(self.look(), ["Gone off: a raw venison."])
        self.at_hour(40)                    # age 53, fourteen: dry at 51
        self.assertRaw()


class TestALateReading(DryMixin, EvenniaTest):
    def test_hours_past_dry_do_not_count_against_it(self):
        self.hang(10)
        self.at_hour(100)                   # age 110; dry at 22
        self.assertDry()


class TestTheWeathersWake(DryMixin, EvenniaTest):
    def test_a_rack_no_one_looks_at_through_the_rain_after(self):
        self.hang()
        self.at_hour(12)
        self.wake("raining")
        self.assertEqual(self.keys(), ["dried venison"])
        self.at_hour(60)                    # 72 hours of rot since
        self.assertDry()

    def test_it_ends_nothing(self):
        self.script.set_weather("raining")
        self.hang()
        self.at_hour(50)                    # age 75
        self.wake()
        self.assertEqual(self.keys(), ["raw venison"])

    def test_a_fault_in_one_rack_leaves_the_rest(self):
        self.hang()
        other = spawn("drying_rack")[0]
        other.move_to(self.field, quiet=True)
        self.piece().move_to(other, quiet=True)
        self.at_hour(12)
        real = drying_rack.DryingRack.dry_what_is_done

        def faulty(rack):
            if rack == self.rack:
                raise RuntimeError("rack")
            return real(rack)

        with mock.patch.object(drying_rack.DryingRack, "dry_what_is_done", faulty), \
                mock.patch("typeclasses.drying_rack.logger.log_trace") as trace:
            self.wake("foggy")
        self.assertEqual(trace.call_count, 1)
        self.assertEqual([thing.key for thing in other.contents], ["dried venison"])
        self.assertEqual(self.script.db.current_weather, "foggy")


class TestEachPieceOnItsOwn(DryMixin, EvenniaTest):
    def test_two_hung_five_hours_apart_are_done_five_hours_apart(self):
        self.hang()
        self.at_hour(5)
        self.hang()
        self.at_hour(12)
        self.look()
        self.assertEqual(self.keys(), ["dried venison", "raw venison"])
        self.at_hour(17)
        self.assertDry(2)


class TestTheDriedPiece(DryMixin, EvenniaCommandTest):
    def test_every_meat_becomes_its_own_dried_form(self):
        raw = [self.hang(proto=proto) for proto in MEATS]
        self.at_hour(12)
        self.look()
        self.assertEqual(
            self.keys(), ["dried rabbit meat", "dried venison", "dried wolf meat"])
        self.assertEqual([piece.pk for piece in raw], [None] * 3)
        for dried in self.rack.contents:
            with self.subTest(dried=dried.key):
                self.assertEqual((dried.shelf_life, dried.restore_amount), (672, 20))
                self.assertIsNone(dried.db.hung)

    def test_it_is_fresh_and_keeps_a_month(self):
        self.hang(20)
        self.at_hour(12)
        self.look()
        (dried,) = self.rack.contents
        self.assertAlmostEqual(dried.age_hours, 0.0)
        self.assertEqual(decay.place(dried), ("exposed", 1.0))
        self.at_hour(12 + 671)
        self.assertEqual(dried.stage, dried.FRESH)
        self.at_hour(12 + 672)
        self.assertEqual(dried.stage, dried.TURNING)

    def test_it_is_not_hung_again(self):
        self.hang()
        self.at_hour(12)
        self.get("dried from rack")
        self.assertEqual(
            self.put("dried venison on rack"), ["Only raw meat and fish can be hung to dry."])

    def test_eat_takes_the_raw_and_saves_the_dried(self):
        self.hang()
        self.at_hour(12)
        self.get("dried from rack")
        self.piece()
        self.char1.traits.hunger.current = 20
        self.call(CmdEat(), "venison")
        left = [thing.key for thing in self.char1.contents if "venison" in thing.key]
        self.assertEqual(left, ["dried venison"])


class TestTheDriedFish(DryMixin, EvenniaCommandTest):
    def dried(self, damage="whole", **catch):
        """A landed fish, hung and dried; the dried one, off the rack."""
        fish, _ = fishing.land(self.char1, a_catch(**catch), damage)
        fish.move_to(self.rack, quiet=True)
        drying_rack.dry_by(fish, 12)
        self.look()
        self.assertIsNone(fish.pk)
        (dried,) = self.rack.contents
        dried.move_to(self.char1, quiet=True)
        return dried

    def test_every_species_becomes_dried_fish(self):
        got = {}
        for proto in FISH:
            dried = self.dried(species=proto)
            got[proto] = (dried.key, dried.shelf_life, dried.db.hung)
            dried.delete()
        self.assertEqual(got, dict.fromkeys(FISH, ("dried fish", 672, None)))

    def test_the_fill_follows_the_raw_ones_size(self):
        self.assertEqual(
            {siz: self.dried(siz=siz).restore_amount for siz in (1, 2, 3, 4, 5, 8)},
            {1: 15, 2: 15, 3: 25, 4: 25, 5: 40, 8: 40})

    def test_one_that_was_never_landed_feeds_as_a_middling_one(self):
        self.hang(proto="cod")
        self.at_hour(12)
        self.look()
        (dried,) = self.rack.contents
        self.assertEqual((dried.key, dried.restore_amount), ("dried fish", 25))

    def test_a_torn_one_is_born_fresh_and_its_look_says_the_size_alone(self):
        dried = self.dried("torn", siz=5)
        self.assertAlmostEqual(dried.age_hours, 0.0)
        self.assertEqual(
            strip_ansi(dried.return_appearance(self.char1)).split(dried.db.desc)[1].split("\n"),
            ["",
             "It is a large one, with as much meat on it as a rabbit.",
             "It is hard and dry."])

    def test_it_is_not_hung_again(self):
        self.dried()
        self.assertEqual(
            self.put("dried fish on rack"), ["Only raw meat and fish can be hung to dry."])

    def test_eat_fish_takes_the_raw_and_then_the_dried(self):
        self.dried(siz=1)
        fishing.land(self.char1, a_catch(siz=1), "whole")
        hunger = self.char1.traits.hunger
        hunger.current = 20
        self.call(CmdEat(), "fish")
        self.assertEqual(hunger.current, 30)
        self.call(CmdEat(), "fish")
        self.assertEqual(hunger.current, 45)


class TestTakenInTheSameCommand(DryMixin, EvenniaCommandTest):
    def test_get_dried_before_anyone_has_looked(self):
        self.hang()
        self.at_hour(12)
        self.assertEqual(
            self.get("dried from rack"), ["You get a dried venison from a drying rack."])

    def test_get_says_what_has_rotted_away(self):
        self.script.set_weather("raining")
        self.hang()
        self.at_hour(48)                    # age 72
        self.hang()
        self.assertEqual(
            self.get("venison from rack"),
            ["Some of what hung here has rotted away.",
             "You get a raw venison from a drying rack."])


class TestTheRacksLook(DryMixin, EvenniaTest):
    def test_an_empty_rack(self):
        self.assertEqual(self.look(), ["Nothing hangs on it."])

    def test_how_far_each_has_come(self):
        for hours in (12, 8, 4, 3.9, 0):
            drying_rack.dry_by(self.hang(), hours)
        self.assertEqual(
            self.look(),
            ["Still wet: two raw venisons.", "Half dry: a raw venison.",
             "Nearly dry: a raw venison.", "Dry: a dried venison."])

    def test_what_the_weather_does(self):
        self.hang()
        wet = "Still wet: a raw venison."
        for state, line in (
            ("raining", "Nothing dries in the rain."),
            ("snowing", "Nothing dries in the snow."),
            ("foggy", "The fog slows the drying."),
        ):
            with self.subTest(state=state):
                self.script.set_weather(state)
                self.assertEqual(self.look(), [wet, line])
        self.script.set_weather("clear")
        self.assertEqual(self.look(), [wet])

    def test_the_weather_is_nothing_to_meat_that_is_dry(self):
        self.hang()
        self.at_hour(12)
        self.look()
        self.script.set_weather("raining")
        self.assertEqual(self.look(), ["Dry: a dried venison."])

    def test_what_has_rotted_away_is_told_once(self):
        self.script.set_weather("raining")
        self.hang()
        self.hang()
        self.at_hour(48)                    # age 72
        self.assertEqual(
            self.look(), ["What hung here has rotted away.", "Nothing hangs on it."])
        self.assertEqual(self.look(), ["Nothing hangs on it."])


class TestTheLogLine(ActivityLogMixin, DryMixin, EvenniaTest):
    def crafts(self):
        return self.activity_records("craft")

    def test_who_hung_it_and_where_the_rack_stands(self):
        self.hang()
        self.char1.location = self.cellar
        self.at_hour(12)
        self.wake()
        (entry,) = self.crafts()
        self.assertEqual(entry["actor"], [self.char1.dbref, self.char1.key])
        self.assertEqual(entry["room"], self.cellar.dbref)
        self.assertEqual(entry["in_room"], self.field.dbref)
        self.assertEqual(
            (entry["recipe"], entry["consumed"], entry["product"]),
            ("dried venison", ["raw venison"], ["dried venison"]))
        self.assertEqual(
            (entry["quality"], entry["tier"], entry["duration"]), (None, None, None))

    def test_a_piece_no_ones_hands_hung_is_the_racks(self):
        piece = spawn("deer_meat")[0]
        piece.move_to(self.rack, quiet=True)
        self.at_hour(12)
        self.look()
        (entry,) = self.crafts()
        self.assertEqual(entry["actor"], [self.rack.dbref, "drying rack"])


class TestAFaultInTheMaking(DryMixin, EvenniaTest):
    def test_the_raw_piece_is_still_there(self):
        piece = self.hang()
        self.at_hour(12)
        with mock.patch("typeclasses.drying_rack.spawn", side_effect=RuntimeError("spawn")), \
                mock.patch("typeclasses.drying_rack.logger.log_trace") as trace:
            self.look()
        self.assertTrue(trace.called)
        self.assertEqual(self.rack.contents, [piece])
        self.assertDry()

    def test_no_half_made_fish_is_left(self):
        fish, _ = fishing.land(self.char1, a_catch(), "whole")
        fish.move_to(self.rack, quiet=True)
        self.at_hour(12)
        before = ObjectDB.objects.count()
        with mock.patch("world.fishing.band_of", side_effect=RuntimeError("size")), \
                mock.patch("typeclasses.drying_rack.logger.log_trace") as trace:
            self.rack.dry_what_is_done()
        self.assertTrue(trace.called)
        self.assertEqual(ObjectDB.objects.count(), before)
        self.assertEqual(self.rack.contents, [fish])

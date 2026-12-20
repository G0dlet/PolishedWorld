"""
The decay clock's two counters (Decay Clock Decomposition DK-T1; DKD2, OQ-DK1).

`world/decay.py` keeps a sheltered and an exposed counter on the weather
script, in effective game hours. One function writes them, `advance()`, which
books the span since the stamp at the rates frozen at the stamp and then reads
the rates anew; a read is the counter plus the span since the stamp at the
frozen rate. The weather has one setter, `WeatherScript.set_weather`, which
both writers use. Each class presses on one mistake:

- TestTheEntrysHundredHours -- the BACKLOG entry's case: a hundred hours of
  summer rain, then clear. A clock that reads the whole span at today's rate
  would fall from 300 to 200 when the rain stops.
- TestAReadBetweenTwoWakes -- the lazy read dropping the span since the stamp
  (DKM2): the counter would stand still between two wakes.
- TestManyReadsAndOne -- a read that writes, or an advance that books a span
  twice: many reads and wakes must say what one says.
- TestASeasonTurningBetweenWakes -- booking at the rates read now and not the
  frozen ones (DKM1): a reading falls when summer turns to autumn.
- TestTheWritersGoThroughTheSetter -- the setter not calling `advance()`
  (DKM3), or the admin command writing the Attribute raw again (DKM4): the
  hour after the change is booked at the old weather's rate.
- TestAClockSetBack -- the span's floor removed (DKM5): a game clock that
  steps back, as it can by up to a minute of runtime after a crash, would
  lower a reading. Time already booked is not booked again.
- TestTheStateSurvivesAFetch -- state kept on the instance and not in
  Attributes: a script fetched anew must read on from where it stood.
- TestAScriptWithNoStateIsSeeded -- a weather script that exists on a
  database before the clock: it must read 0 and go forward, with nothing run
  on it, and not read the whole game time since the epoch as a span.
- TestTheTablesStandInTwoPlaces -- for one commit the rates live in
  `world/decay.py` and in `typeclasses/corpse.py` (until DK-T3); a change to
  one must fail here.
- TestAFaultInTheClockLeavesTheWeather -- OQ-DK1 (Adam, 2026-12-20): a fault
  in `advance()` is caught apart from the roll, so the weather still turns
  (DKM16, the clock put back inside the roll's `try`).

Clock: `world.gametime_utils.get_absolute_gametime` and `get_season` are
pinned to `self.now` and `self.season`, which each test moves by hand.
"""

from contextlib import ExitStack
from unittest import mock

from evennia import GLOBAL_SCRIPTS
from evennia.scripts.models import ScriptDB
from evennia.utils.test_resources import EvenniaCommandTest, EvenniaTest

from commands.admin_commands import CmdWeather
from typeclasses import corpse as corpse_module
from world import death_contract, decay, gametime_utils

NOW = 10_000_000          # absolute game seconds; far from 0 on purpose
HOUR = 3600


class ClockMixin:
    """Pin the game clock and the season, and give the script a clean state."""

    def setUp(self):
        super().setUp()
        self.now = NOW
        self.season = "summer"
        self._stack = ExitStack()
        self._stack.enter_context(mock.patch.object(
            gametime_utils, "get_absolute_gametime", side_effect=lambda: self.now
        ))
        self._stack.enter_context(mock.patch.object(
            gametime_utils, "get_season", side_effect=lambda: self.season
        ))
        self._stack.enter_context(
            mock.patch("world.weather.broadcast_weather_change")
        )
        self._stack.enter_context(
            mock.patch("commands.admin_commands.broadcast_weather_change")
        )
        self.script = GLOBAL_SCRIPTS.weather
        for key in decay.STATE_ATTRIBUTES:
            self.script.attributes.remove(key)
        self.script.db.current_weather = "clear"
        self.script.db.previous_weather = "clear"

    def tearDown(self):
        self._stack.close()
        super().tearDown()

    def at_hour(self, hours):
        self.now = NOW + int(hours * HOUR)

    def exposed(self):
        return decay.counter(decay.EXPOSED, self.script)

    def sheltered(self):
        return decay.counter(decay.SHELTERED, self.script)


class TestTheEntrysHundredHours(ClockMixin, EvenniaTest):
    def test_the_rain_stopping_does_not_lower_the_exposed_counter(self):
        self.script.set_weather("raining")
        self.at_hour(100)
        self.assertAlmostEqual(self.exposed(), 300.0)
        self.script.set_weather("clear")
        self.assertAlmostEqual(self.exposed(), 300.0)
        self.at_hour(110)
        self.assertAlmostEqual(self.exposed(), 320.0)

    def test_the_sheltered_counter_reads_the_season_alone(self):
        self.script.set_weather("raining")
        self.at_hour(100)
        self.script.set_weather("clear")
        self.at_hour(110)
        self.assertAlmostEqual(self.sheltered(), 220.0)


class TestAReadBetweenTwoWakes(ClockMixin, EvenniaTest):
    def test_a_read_counts_the_span_since_the_stamp(self):
        decay.advance(self.script)
        self.at_hour(1.75)
        self.assertAlmostEqual(self.exposed(), 3.5)
        self.assertAlmostEqual(self.sheltered(), 3.5)


class TestManyReadsAndOne(ClockMixin, EvenniaTest):
    def test_reads_in_between_change_nothing(self):
        self.script.set_weather("raining")
        for hours in (3, 5, 7):
            self.at_hour(hours)
            self.exposed()
            self.sheltered()
        self.at_hour(10)
        self.assertAlmostEqual(self.exposed(), 30.0)

    def test_a_wake_every_hour_books_what_one_wake_books(self):
        self.script.set_weather("raining")
        for hours in range(1, 11):
            self.at_hour(hours)
            decay.advance(self.script)
        many = self.exposed()
        for key in decay.STATE_ATTRIBUTES:
            self.script.attributes.remove(key)
        self.at_hour(0)
        decay.advance(self.script)
        self.at_hour(10)
        decay.advance(self.script)
        self.assertAlmostEqual(many, 30.0)
        self.assertAlmostEqual(self.exposed(), many)


class TestASeasonTurningBetweenWakes(ClockMixin, EvenniaTest):
    def test_the_turn_takes_effect_at_the_next_wake(self):
        self.script.set_weather("raining")
        self.at_hour(1)
        self.season = "autumn"
        self.assertAlmostEqual(self.exposed(), 3.0)
        decay.advance(self.script)
        self.assertAlmostEqual(self.exposed(), 3.0)
        self.at_hour(2)
        self.assertAlmostEqual(self.exposed(), 4.5)


class TestTheWritersGoThroughTheSetter(ClockMixin, EvenniaCommandTest):
    def test_the_admin_command_books_the_hour_after_at_the_new_rate(self):
        decay.advance(self.script)
        self.at_hour(10)
        self.call(CmdWeather(), "raining", "Weather set to: raining")
        self.assertEqual(self.script.db.current_weather, "raining")
        self.assertEqual(self.script.db.previous_weather, "clear")
        self.at_hour(11)
        self.assertAlmostEqual(self.exposed(), 23.0)

    def test_the_wake_books_the_hour_after_at_the_new_rate(self):
        decay.advance(self.script)
        self.at_hour(10)
        with mock.patch("world.weather.roll_weather", return_value="raining"):
            self.script.at_repeat()
        self.assertEqual(self.script.db.current_weather, "raining")
        self.assertEqual(self.script.db.previous_weather, "clear")
        self.at_hour(11)
        self.assertAlmostEqual(self.exposed(), 23.0)


class TestAClockSetBack(ClockMixin, EvenniaTest):
    def test_a_reading_does_not_fall(self):
        decay.advance(self.script)
        self.at_hour(50)
        decay.advance(self.script)
        self.assertAlmostEqual(self.exposed(), 100.0)
        self.at_hour(0)
        self.assertAlmostEqual(self.exposed(), 100.0)
        decay.advance(self.script)
        self.assertAlmostEqual(self.exposed(), 100.0)

    def test_time_already_booked_is_not_booked_again(self):
        decay.advance(self.script)
        self.at_hour(50)
        decay.advance(self.script)
        self.at_hour(0)
        decay.advance(self.script)
        self.at_hour(60)
        self.assertAlmostEqual(self.exposed(), 120.0)


class TestTheStateSurvivesAFetch(ClockMixin, EvenniaTest):
    def test_a_script_fetched_anew_reads_on(self):
        self.script.set_weather("raining")
        self.at_hour(7)
        decay.advance(self.script)
        script_id = self.script.id
        ScriptDB.flush_cached_instance(self.script, force=True)
        fetched = ScriptDB.objects.get(id=script_id)
        self.assertIsNot(fetched, self.script)
        counters = fetched.db.decay_counters
        self.assertAlmostEqual(counters[decay.EXPOSED], 21.0)
        self.assertIsInstance(counters[decay.EXPOSED], float)
        self.assertIsInstance(fetched.db.decay_stamp, int)
        self.at_hour(8)
        self.assertAlmostEqual(decay.counter(decay.EXPOSED, fetched), 24.0)


class TestAScriptWithNoStateIsSeeded(ClockMixin, EvenniaTest):
    def test_a_read_with_no_state_reads_zero_and_goes_forward(self):
        self.assertIsNone(self.script.db.decay_stamp)
        self.assertEqual(self.exposed(), 0.0)
        self.assertEqual(self.script.db.decay_stamp, NOW)
        self.at_hour(1)
        self.assertAlmostEqual(self.exposed(), 2.0)

    def test_a_wake_with_no_state_seeds_it(self):
        decay.advance(self.script)
        self.assertEqual(self.exposed(), 0.0)
        self.assertEqual(self.script.db.decay_stamp, NOW)


class TestTheTablesStandInTwoPlaces(EvenniaTest):
    def test_the_corpse_and_the_clock_carry_the_same_rates(self):
        self.assertEqual(decay.SEASON_RATES, corpse_module._SEASON_MODIFIERS)
        self.assertEqual(decay.WEATHER_RATES, corpse_module._WEATHER_MODIFIERS)

    def test_the_fastest_rate_is_the_death_contracts(self):
        self.assertEqual(decay.fastest_rate(), 3.0)
        self.assertEqual(decay.fastest_rate(), death_contract.fastest_decay_modifier())


class TestAFaultInTheClockLeavesTheWeather(ClockMixin, EvenniaTest):
    def test_the_wake_still_turns_the_weather(self):
        with mock.patch.object(decay, "advance", side_effect=RuntimeError("boom")), \
                mock.patch("evennia.utils.logger.log_trace") as trace, \
                mock.patch("world.weather.roll_weather", return_value="raining"):
            self.script.at_repeat()
        self.assertEqual(self.script.db.current_weather, "raining")
        self.assertTrue(trace.called)

    def test_the_setter_still_writes_the_weather(self):
        with mock.patch.object(decay, "advance", side_effect=RuntimeError("boom")), \
                mock.patch("evennia.utils.logger.log_trace") as trace:
            self.script.set_weather("foggy")
        self.assertEqual(self.script.db.current_weather, "foggy")
        self.assertEqual(self.script.db.previous_weather, "clear")
        self.assertTrue(trace.called)

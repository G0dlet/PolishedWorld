"""
The decay clock's counters (Decay Clock Decomposition DK-T1; DKD2, OQ-DK1),
and the third, the drying one (Food Decomposition FO-T7; FOD5).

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
- TestTheContractReadsTheClock -- the death contract's bound typed or read
  from elsewhere: since DK-T3 the rates live only in `world/decay.py`, and
  the contract's fastest modifier is the clock's `fastest_rate()`.
- TestAFaultInTheClockLeavesTheWeather -- OQ-DK1 (Adam, 2026-12-20): a fault
  in `advance()` is caught apart from the roll, so the weather still turns
  (DKM16, the clock put back inside the roll's `try`).

The drying counter (Food Decomposition FO-T7; FOD5):

- TestTheDryingCounter -- the rain or the fog read at the wrong rate (FOM26,
  FOM27), or the season left out (FOM28): a hundred hours of each weather in
  each season, against numbers typed here. The table must name every weather
  there is: a new one asks for a decision, and until then dries nothing.
- TestTheDryingCounterStandsAndGoes -- a counter that falls when the weather
  or the season turns.
- TestAScriptWithTwoCounters -- a database from before the third counter: the
  missing counter raised on (FOM29); the two that are there losing something
  at the next `advance()`; and a missing frozen rate read as the rate now
  (FOM52), which is the new weather's when the setter calls `advance()` and
  so makes a reading fall (Adam, 2026-12-23: a missing rate is 0).

An item's record (DK-T2; DKD3, DKD5, OQ-DK2), on a plain Object:

- TestAMoveIntoACellar -- the place read live, or a settle that restarts the
  age: started in a field and settled into a cellar, the age must not fall
  and the pace must change.
- TestTheRecordHoldsThePlace -- `age` reading the room and not the record
  (DKM6): a cellar flag cleared under a lying thing, or a raw assignment of
  `location` (Decay DKP15, a known hole), is not read until a settle.
- TestTwoSettlesInARow -- `settle` keeping the old anchor (DKM7), which books
  the span since the start again at every settle.
- TestBornWithHoursUsed -- `start` dropping `used` (DKM8): meat and fish are
  born with an age (Cooking E3, Fishing FD3).
- TestAgeBy -- `age_by` adding to the wrong place or leaving the old place in
  the record.
- TestAReadWritesNothing -- `age` writing the record.
- TestThePlace -- the cellar's factor read as 1 (DKM9); a thing in a chest
  reading the chest and not the chest's room (the walk out stopping short;
  until FO-T1 the test carried the thing, which now has a place of its own);
  OQ-DK2 (Adam, 2026-12-20): a thing with no room reads *exposed* at factor 1,
  and the record is one Attribute, `db.decay`.
- TestNoRecord -- `age` or `settle` on a thing never started must fail loud,
  not read as fresh.

What is carried (Food Decomposition FO-T1; FOD2, FOD3, OQ-FO1):

- TestACarriedThing -- the holder's row reading the exposed counter (FOM1):
  carried in summer rain, a thing ages at the season's 2 and not the
  field's 3; carried into a cellar it reads no cellar; in a chest in a pack
  it reads its carrier; and a creature that carries is a holder too
  (OQ-FO1, Adam, 2026-12-21: the walk asks `is_body()`, never the class).
- TestACarriedThingInStone -- the statue's factor read as 1 (FOM2): a thing a
  statue carries does not age; a carrier that turns to stone and back, with
  a settle at each, keeps the age it had and adds nothing for the span as
  stone. The stone is `is_statue` patched on a character with a player.
- TestSettleCarried -- `settle_carried` stopping at the pack's first level
  (FOM3), or settling a thing with no record and so raising (FOM4); a thing
  on the floor is not the pack's.

Clock: `world.gametime_utils.get_absolute_gametime` and `get_season` are
pinned to `self.now` and `self.season`, which each test moves by hand.
"""

from contextlib import ExitStack
from unittest import mock

from evennia import GLOBAL_SCRIPTS, create_object
from evennia.scripts.models import ScriptDB
from evennia.utils.test_resources import EvenniaCommandTest, EvenniaTest

from commands.admin_commands import CmdWeather
from typeclasses.characters import Character
from world import death_contract, decay, gametime_utils, weather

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


class TestTheContractReadsTheClock(EvenniaTest):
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


class DryingMixin(ClockMixin):
    def drying(self):
        return decay.counter("drying", self.script)


class TestTheDryingCounter(DryingMixin, EvenniaTest):
    def test_a_hundred_hours_of_each_weather_in_each_season(self):
        expected = {
            ("spring", "clear"): 100.0, ("spring", "foggy"): 50.0,
            ("spring", "raining"): 0.0, ("spring", "snowing"): 0.0,
            ("summer", "clear"): 200.0, ("summer", "foggy"): 100.0,
            ("summer", "raining"): 0.0, ("summer", "snowing"): 0.0,
            ("autumn", "clear"): 100.0, ("autumn", "foggy"): 50.0,
            ("autumn", "raining"): 0.0, ("autumn", "snowing"): 0.0,
            ("winter", "clear"): 50.0, ("winter", "foggy"): 25.0,
            ("winter", "raining"): 0.0, ("winter", "snowing"): 0.0,
        }
        read = {}
        for season, state in expected:
            for key in decay.STATE_ATTRIBUTES:
                self.script.attributes.remove(key)
            self.season = season
            self.at_hour(0)
            self.script.set_weather(state)
            self.at_hour(100)
            read[season, state] = round(self.drying(), 6)
        self.assertEqual(read, expected)

    def test_the_table_names_every_weather(self):
        self.assertEqual(set(decay.DRYING_RATES), set(weather.WEATHER_STATES))

    def test_a_weather_with_no_row_dries_nothing(self):
        self.assertEqual(decay.rates("summer", "hailing")["drying"], 0.0)


class TestTheDryingCounterStandsAndGoes(DryingMixin, EvenniaTest):
    def test_it_never_falls_when_the_weather_or_the_season_turns(self):
        decay.advance(self.script)
        self.at_hour(10)                        # ten clear hours of summer
        self.assertAlmostEqual(self.drying(), 20.0)
        self.script.set_weather("raining")
        self.assertAlmostEqual(self.drying(), 20.0)
        self.at_hour(20)
        self.assertAlmostEqual(self.drying(), 20.0)
        self.script.set_weather("foggy")
        self.at_hour(30)
        self.assertAlmostEqual(self.drying(), 30.0)
        self.season = "winter"
        self.script.set_weather("clear")
        self.assertAlmostEqual(self.drying(), 30.0)
        self.at_hour(40)
        self.assertAlmostEqual(self.drying(), 35.0)


class TestAScriptWithTwoCounters(DryingMixin, EvenniaTest):
    def setUp(self):
        super().setUp()
        self.script.attributes.add(
            decay.COUNTERS_ATTR, {"sheltered": 100.0, "exposed": 200.0})
        self.script.attributes.add(decay.STAMP_ATTR, NOW)
        self.script.attributes.add(
            decay.RATES_ATTR, {"sheltered": 2.0, "exposed": 2.0})

    def test_the_third_reads_zero_and_the_read_writes_nothing(self):
        self.at_hour(2)
        self.assertEqual(self.drying(), 0.0)
        self.assertEqual(
            set(self.script.attributes.get(decay.COUNTERS_ATTR)),
            {"sheltered", "exposed"})

    def test_the_two_lose_nothing_at_the_next_wake(self):
        self.at_hour(2)
        decay.advance(self.script)
        self.assertAlmostEqual(self.sheltered(), 104.0)
        self.assertAlmostEqual(self.exposed(), 204.0)
        self.assertEqual(
            set(self.script.attributes.get(decay.COUNTERS_ATTR)),
            {"sheltered", "exposed", "drying"})

    def test_the_third_goes_forward_from_the_next_wake(self):
        self.at_hour(2)
        decay.advance(self.script)
        self.assertEqual(self.drying(), 0.0)
        self.at_hour(5)
        self.assertAlmostEqual(self.drying(), 6.0)

    def test_the_first_turn_of_the_weather_does_not_lower_a_reading(self):
        self.at_hour(2)
        before = self.drying()
        self.script.set_weather("raining")
        self.assertGreaterEqual(self.drying(), before)


OBJECT = "typeclasses.objects.Object"
CONTAINER = "typeclasses.containers.Container"
CREATURE = "typeclasses.creatures.Creature"


class RecordMixin(ClockMixin):
    """A summer field (room1, outdoors) and a cellar (room2, indoors, cold)."""

    def setUp(self):
        super().setUp()
        self.field = self.room1
        self.cellar = self.room2
        self.field.db.is_indoor = False
        self.field.db.is_cold_storage = False
        self.cellar.db.is_indoor = True
        self.cellar.db.is_cold_storage = True

    def thing(self, location=None, key="thing"):
        return create_object(OBJECT, key=key, location=location)


class TestAMoveIntoACellar(RecordMixin, EvenniaTest):
    def test_the_age_does_not_fall_and_the_pace_changes(self):
        self.script.set_weather("raining")
        thing = self.thing(self.field)
        decay.start(thing)
        self.at_hour(20)
        self.assertAlmostEqual(decay.age(thing), 60.0)
        thing.location = self.cellar
        decay.settle(thing)
        self.assertAlmostEqual(decay.age(thing), 60.0)
        self.at_hour(40)
        self.assertAlmostEqual(decay.age(thing), 70.0)


class TestTheRecordHoldsThePlace(RecordMixin, EvenniaTest):
    def test_a_flag_cleared_under_a_lying_thing_waits_for_a_settle(self):
        thing = self.thing(self.cellar)
        decay.start(thing)
        self.at_hour(10)
        self.cellar.db.is_cold_storage = False
        self.at_hour(20)
        self.assertAlmostEqual(decay.age(thing), 10.0)
        decay.settle(thing)
        self.at_hour(30)
        self.assertAlmostEqual(decay.age(thing), 30.0)

    def test_a_raw_location_is_not_an_event(self):
        thing = self.thing(self.cellar)
        decay.start(thing)
        thing.location = self.field
        self.at_hour(10)
        self.assertAlmostEqual(decay.age(thing), 5.0)


class TestTwoSettlesInARow(RecordMixin, EvenniaTest):
    def test_the_span_is_booked_once(self):
        self.script.set_weather("raining")
        thing = self.thing(self.field)
        decay.start(thing)
        self.at_hour(10)
        decay.settle(thing)
        decay.settle(thing)
        self.assertAlmostEqual(decay.age(thing), 30.0)
        self.at_hour(20)
        decay.settle(thing)
        self.assertAlmostEqual(decay.age(thing), 60.0)


class TestBornWithHoursUsed(RecordMixin, EvenniaTest):
    def test_a_thing_born_older_ages_from_there(self):
        self.script.set_weather("raining")
        thing = self.thing(self.field)
        decay.start(thing, used=30)
        self.assertAlmostEqual(decay.age(thing), 30.0)
        self.at_hour(2)
        self.assertAlmostEqual(decay.age(thing), 36.0)


class TestAgeBy(RecordMixin, EvenniaTest):
    def test_age_by_adds_hours_and_reads_the_place_again(self):
        thing = self.thing(self.field)
        decay.start(thing)
        thing.location = self.cellar
        self.at_hour(4)
        decay.age_by(thing, 1000)
        self.assertAlmostEqual(decay.age(thing), 1008.0)
        record = thing.db.decay
        self.assertEqual(record["counter"], decay.SHELTERED)
        self.assertEqual(record["factor"], decay.COLD_STORAGE_FACTOR)
        self.at_hour(8)
        self.assertAlmostEqual(decay.age(thing), 1010.0)


class TestAReadWritesNothing(RecordMixin, EvenniaTest):
    def test_the_record_is_equal_before_and_after_a_reading(self):
        thing = self.thing(self.field)
        decay.start(thing)
        before = dict(thing.db.decay)
        self.at_hour(5)
        decay.age(thing)
        decay.age(thing)
        self.assertEqual(dict(thing.db.decay), before)


class TestThePlace(RecordMixin, EvenniaTest):
    def test_the_cellar_is_sheltered_at_a_quarter(self):
        thing = self.thing(self.cellar)
        self.assertEqual(decay.place(thing), (decay.SHELTERED, 0.25))
        self.assertAlmostEqual(decay.rate_at(thing), 0.5)

    def test_the_field_in_summer_rain_is_exposed_at_three(self):
        self.script.set_weather("raining")
        thing = self.thing(self.field)
        self.assertEqual(decay.place(thing), (decay.EXPOSED, 1.0))
        self.assertAlmostEqual(decay.rate_at(thing), 3.0)

    def test_a_thing_in_a_chest_reads_the_chests_room(self):
        chest = create_object(CONTAINER, key="chest", location=self.cellar)
        thing = self.thing(chest)
        self.assertEqual(decay.place(thing), (decay.SHELTERED, 0.25))

    def test_a_thing_with_no_room_is_exposed_at_one(self):
        self.script.set_weather("raining")
        thing = self.thing(None)
        self.assertIsNone(thing.location)
        self.assertEqual(decay.place(thing), (decay.EXPOSED, 1.0))
        decay.start(thing)
        self.at_hour(1)
        self.assertAlmostEqual(decay.age(thing), 3.0)

    def test_the_record_is_one_attribute_with_four_keys(self):
        thing = self.thing(self.cellar)
        decay.start(thing, used=2)
        keys = [attr.key for attr in thing.attributes.all()]
        self.assertEqual(keys.count(decay.RECORD_ATTR), 1)
        record = thing.db.decay
        self.assertEqual(sorted(record), ["anchor", "counter", "factor", "used"])
        self.assertIsInstance(record["used"], float)
        self.assertIsInstance(record["anchor"], float)
        self.assertIsInstance(record["factor"], float)


class TestNoRecord(RecordMixin, EvenniaTest):
    def test_age_without_a_start_fails(self):
        thing = self.thing(self.field)
        with self.assertRaises(ValueError):
            decay.age(thing)

    def test_settle_without_a_start_fails(self):
        thing = self.thing(self.field)
        with self.assertRaises(ValueError):
            decay.settle(thing)


class TestACarriedThing(RecordMixin, EvenniaTest):
    """A thing carried by a character with a player: sheltered, factor 1."""

    def setUp(self):
        super().setUp()
        self.char1.location = self.field
        self.assertFalse(self.char1.is_statue)   # a receipt: char1 has a player

    def test_a_thing_carried_in_the_rain_ages_at_the_season_alone(self):
        self.script.set_weather("raining")
        thing = self.thing(self.char1)
        self.assertEqual(decay.place(thing), (decay.SHELTERED, 1.0))
        decay.start(thing)
        self.at_hour(10)
        self.assertAlmostEqual(decay.age(thing), 20.0)

    def test_a_thing_carried_into_a_cellar_reads_no_cellar(self):
        self.char1.location = self.cellar
        thing = self.thing(self.char1)
        self.assertEqual(decay.place(thing), (decay.SHELTERED, 1.0))

    def test_a_thing_in_a_chest_in_the_pack_reads_its_carrier(self):
        self.script.set_weather("raining")
        chest = create_object(CONTAINER, key="chest", location=self.char1)
        thing = self.thing(chest)
        self.assertEqual(decay.place(thing), (decay.SHELTERED, 1.0))

    def test_a_creature_that_carries_is_a_holder(self):
        self.script.set_weather("raining")
        creature = create_object(CREATURE, key="wolf", location=self.field)
        thing = self.thing(creature)
        self.assertEqual(decay.place(thing), (decay.SHELTERED, 1.0))


class TestACarriedThingInStone(RecordMixin, EvenniaTest):
    """A thing carried by a statue: sheltered, factor 0."""

    def stone(self):
        return mock.patch.object(
            Character, "is_statue", new_callable=mock.PropertyMock,
            return_value=True,
        )

    def test_a_thing_carried_by_a_statue_does_not_age(self):
        self.script.set_weather("raining")
        self.char2.location = self.field
        self.assertTrue(self.char2.is_statue)    # a receipt: char2 has none
        thing = self.thing(self.char2)
        self.assertEqual(decay.place(thing), (decay.SHELTERED, 0.0))
        decay.start(thing, used=5)
        self.at_hour(10)
        self.assertAlmostEqual(decay.age(thing), 5.0)

    def test_a_carrier_turning_to_stone_and_back_keeps_its_age(self):
        self.script.set_weather("raining")
        self.char1.location = self.field
        thing = self.thing(self.char1)
        decay.start(thing)
        self.at_hour(10)
        self.assertAlmostEqual(decay.age(thing), 20.0)
        with self.stone():
            self.assertTrue(self.char1.is_statue)
            decay.settle_carried(self.char1)
            self.assertAlmostEqual(decay.age(thing), 20.0)
            self.at_hour(30)
            self.assertAlmostEqual(decay.age(thing), 20.0)
        self.assertFalse(self.char1.is_statue)
        decay.settle_carried(self.char1)
        self.assertAlmostEqual(decay.age(thing), 20.0)
        self.at_hour(35)
        self.assertAlmostEqual(decay.age(thing), 30.0)


class TestSettleCarried(RecordMixin, EvenniaTest):
    """`settle_carried(char)`: the whole pack, containers too, records only."""

    def setUp(self):
        super().setUp()
        self.script.set_weather("raining")
        self.char1.location = self.field

    def started_in_the_field(self):
        """A thing started on the field's exposed counter, then moved raw."""
        thing = self.thing(self.field)
        decay.start(thing)
        return thing

    def test_it_reaches_a_thing_in_a_chest_in_the_pack(self):
        chest = create_object(CONTAINER, key="chest", location=self.char1)
        loose, deep = self.started_in_the_field(), self.started_in_the_field()
        loose.location = self.char1
        deep.location = chest
        self.at_hour(10)
        self.assertEqual(decay.settle_carried(self.char1), 2)
        for thing in (loose, deep):
            self.assertAlmostEqual(decay.age(thing), 30.0)
            self.assertEqual(thing.db.decay["counter"], decay.SHELTERED)
        self.at_hour(20)
        self.assertAlmostEqual(decay.age(deep), 50.0)

    def test_it_leaves_a_thing_with_no_record_alone(self):
        chest = create_object(CONTAINER, key="chest", location=self.char1)
        bare = self.thing(chest, key="stone")
        self.assertEqual(decay.settle_carried(self.char1), 0)
        self.assertFalse(bare.attributes.has(decay.RECORD_ATTR))

    def test_a_thing_on_the_floor_is_not_the_packs(self):
        thing = self.started_in_the_field()
        before = dict(thing.db.decay)
        self.at_hour(10)
        self.assertEqual(decay.settle_carried(self.char1), 0)
        self.assertEqual(dict(thing.db.decay), before)

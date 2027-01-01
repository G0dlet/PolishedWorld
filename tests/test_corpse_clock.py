"""
The corpse on the decay clock (Decay Clock Decomposition DK-T3; DKD4, DKD5,
OQ-DK3).

A corpse's age is its record's (`world/decay.py`): started in
`at_object_creation`, settled in `at_post_move`, and read by
`_elapsed_game_hours()`, which adopts a body from before the clock first. The
grace still reads the unscaled clock; the death contract reads the clock's
`fastest_rate()`. Each class presses on one mistake:

- TestTheEntrysCase -- BACKLOG *Decay time can run backwards when the weather
  turns*: a body that lay twenty hours in summer rain must not look fresher
  when the rain stops, its stage must not step back, and an expired body must
  not come back. Red on `main`, where the whole span is read at today's rate.
- TestABodyIndoors -- the corpse reading the exposed counter indoors (DKM15):
  rain does not reach a body under a roof (DKD4).
- TestAMovedBody -- `at_post_move` not settling (DKM12): a body moved into a
  cellar, by `move_to` or by a staff `tel`, must keep its age and change its
  pace.
- TestAdoption -- a body from before the clock adopted at the neutral rate
  (DKM10), or adopted again at every reading (DKM11): it must read what the
  old product read at its first reading, and only more after; a reading must
  leave its record as it was.
- TestAMoveAdoptsFirst -- OQ-DK3 (Adam, 2026-12-20, A): a body from before
  the clock moved before anyone looked at it. `settle` refuses a thing with
  no record, so the move must adopt first -- at the place it reached -- and
  never reach the log.
- TestTheContractsWords -- the death contract's words, as strings, equal to
  what they were before the clock (`eeab16d`): the shortest keep is still
  derived from a fastest rate of 3.0 (DKD4, DKM13).

Clock: as `tests/test_decay.py` -- the game clock and season pinned to
`self.now` and `self.season` (summer), the weather script's clock state
cleared. The field is room1 (outdoors), the cellar room2 (indoors, cold).
"""

from unittest import mock

from evennia import create_object
from evennia.commands.default.building import CmdTeleport
from evennia.utils.test_resources import EvenniaCommandTest, EvenniaTest

from tests.test_decay import RecordMixin
from typeclasses.corpse import ROTTING, STALE
from world import death_contract, decay

CORPSE = "typeclasses.corpse.Corpse"
TRACE = "typeclasses.corpse.logger.log_trace"

# The contract's words before the clock (`eeab16d`, unchanged at `8c9f075`),
# written out by hand, so that a change is a decision and not a drift. Since Sleep
# and Bedroll NI-T9 it is sleep that mends the weariness, and not rest.
NO_BODY_LINE = (
    "|RYou have died.|n\nYou leave no body behind; what you carried is still "
    "with you. Death's Chill will pass. Sleep mends the weariness that comes "
    "with it. See |whelp death|n."
)
BODY_LINE = (
    "|RYou have died.|n\nYour body lies at Room. It keeps your belongings for "
    "at least 4 in-game days, and for the first 3 in-game days only you may "
    "take from it. Death's Chill will pass. Sleep mends the weariness that "
    "comes with it. See |whelp death|n."
)
HELP_TEXT = "\n\n".join([
    (
        'Death is not the end of your character.'
    ),
    (
        'When you die, your body stays where you fell, and everything you '
        'carried (bar the rare soulbound item) goes into it. So does the '
        'coin in your purse, as a pile of coins. You return to life at your'
        ' respawn point with an empty purse.'
    ),
    (
        '|wYour body|n keeps your belongings for at least 4 in-game days '
        '(about 24 real hours); longer in the cold, shorter in summer heat '
        'and rain. Then it crumbles, and whatever is still inside lies '
        'where it fell, for anyone to take.'
    ),
    (
        '|wYour claim|n: for the first 3 in-game days (about 18 real hours)'
        ' only you may take from your body. After that, anyone who finds it'
        ' may. In a haven, only you may take from it, for as long as it '
        'lies there. Looking at the body shows how long your claim lasts.'
    ),
    (
        "|wDeath's Chill|n: a weakness that passes on its own after about 5"
        ' real minutes. Sleep mends the weariness that comes with it.'
    ),
    (
        "The world's clock stands still while the server is down, so "
        'downtime does not shorten either window.'
    ),
    (
        'To take something back: |wget <item> from corpse|n, and |wget '
        'coins from corpse|n for your coin.'
    ),
])


class CorpseMixin(RecordMixin):
    def corpse(self, location=None, key="carcass"):
        return create_object(CORPSE, key=key, location=location or self.field)

    def from_before_the_clock(self, location=None):
        """A body with no record, dead at the hour the test stands at."""
        body = self.corpse(location)
        body.attributes.remove(decay.RECORD_ATTR)
        self.assertFalse(body.attributes.has(decay.RECORD_ATTR))   # receipt
        return body


class TestTheEntrysCase(CorpseMixin, EvenniaTest):
    def test_the_age_does_not_fall_when_the_rain_stops(self):
        self.script.set_weather("raining")
        body = self.corpse()
        self.at_hour(20)
        self.assertAlmostEqual(body._elapsed_game_hours(), 60.0)
        self.script.set_weather("clear")
        self.assertAlmostEqual(body._elapsed_game_hours(), 60.0)
        self.at_hour(30)
        self.assertAlmostEqual(body._elapsed_game_hours(), 80.0)

    def test_the_stage_never_steps_back(self):
        self.script.set_weather("raining")
        body = self.corpse()
        self.at_hour(20)                       # 60 hours: rotting
        self.assertEqual(body.decay_stage, ROTTING)
        self.script.set_weather("clear")       # the old product: 40, stale
        self.assertEqual(body.decay_stage, ROTTING)
        self.assertNotEqual(body.decay_stage, STALE)

    def test_an_expired_body_does_not_come_back(self):
        self.script.set_weather("raining")
        body = self.corpse()
        self.at_hour(50)                       # 150 hours, past 144
        self.assertTrue(body.is_expired)
        self.script.set_weather("clear")       # the old product: 100
        self.assertTrue(body.is_expired)


class TestABodyIndoors(CorpseMixin, EvenniaTest):
    def test_rain_does_not_reach_a_body_under_a_roof(self):
        temple = self.cellar
        temple.db.is_cold_storage = False
        self.script.set_weather("raining")
        body = self.corpse(temple)
        self.at_hour(10)
        # Summer alone, 2.0: not summer rain's 3.0.
        self.assertAlmostEqual(body._elapsed_game_hours(), 20.0)


class TestAMovedBody(CorpseMixin, EvenniaCommandTest):
    def _twenty_hours_in_the_rain(self):
        self.script.set_weather("raining")
        body = self.corpse()
        self.at_hour(20)
        self.assertAlmostEqual(body._elapsed_game_hours(), 60.0)
        return body

    def _then_twenty_in_the_cellar(self, body):
        self.assertEqual(body.location, self.cellar)        # receipt: it moved
        self.assertAlmostEqual(body._elapsed_game_hours(), 60.0)
        self.at_hour(40)
        # 20 hours at summer x the cellar's 0.25 = 10; not summer rain's 60.
        self.assertAlmostEqual(body._elapsed_game_hours(), 70.0)

    def test_move_to_changes_the_pace_and_not_the_age(self):
        body = self._twenty_hours_in_the_rain()
        body.move_to(self.cellar, quiet=True)
        self._then_twenty_in_the_cellar(body)

    def test_a_staff_tel_changes_the_pace_and_not_the_age(self):
        body = self._twenty_hours_in_the_rain()
        self.call(CmdTeleport(), f"carcass = {self.cellar.dbref}")
        self._then_twenty_in_the_cellar(body)


class TestAdoption(CorpseMixin, EvenniaTest):
    def test_first_reading_is_the_old_products_then_only_more(self):
        self.script.set_weather("raining")
        body = self.from_before_the_clock()
        self.at_hour(20)
        # The old product: 20 hours x summer 2.0 x rain 1.5.
        self.assertAlmostEqual(body._elapsed_game_hours(), 60.0)
        self.script.set_weather("clear")
        self.assertAlmostEqual(body._elapsed_game_hours(), 60.0)
        self.at_hour(25)
        self.assertAlmostEqual(body._elapsed_game_hours(), 70.0)

    def test_a_later_reading_leaves_the_record_as_it_was(self):
        self.script.set_weather("raining")
        body = self.from_before_the_clock()
        self.at_hour(20)
        body._elapsed_game_hours()
        adopted = dict(body.attributes.get(decay.RECORD_ATTR))
        self.at_hour(25)
        body._elapsed_game_hours()
        self.assertEqual(dict(body.attributes.get(decay.RECORD_ATTR)), adopted)

    def test_a_body_in_a_cellar_is_adopted_at_its_place(self):
        self.script.set_weather("raining")
        body = self.from_before_the_clock(self.cellar)
        self.at_hour(20)
        # Sheltered, summer 2.0 x the cellar's 0.25: the rain does not count.
        self.assertAlmostEqual(body._elapsed_game_hours(), 10.0)


class TestAMoveAdoptsFirst(CorpseMixin, EvenniaTest):
    def test_a_body_from_before_the_clock_moves_without_a_fault(self):
        self.script.set_weather("raining")
        body = self.from_before_the_clock()
        self.at_hour(20)
        with mock.patch(TRACE) as trace:
            body.move_to(self.cellar, quiet=True)
        self.assertFalse(trace.called)
        self.assertTrue(body.attributes.has(decay.RECORD_ATTR))
        # Adopted where it arrived: 20 hours x summer 2.0 x the cellar's 0.25.
        self.assertAlmostEqual(body._elapsed_game_hours(), 10.0)
        self.at_hour(40)
        self.assertAlmostEqual(body._elapsed_game_hours(), 20.0)


class TestTheContractsWords(EvenniaTest):
    def test_the_line_with_no_body(self):
        self.assertEqual(death_contract.death_message(), NO_BODY_LINE)

    def test_the_line_with_a_body(self):
        self.assertEqual(death_contract.death_message(self.room1), BODY_LINE)

    def test_help_death(self):
        self.assertEqual(death_contract.help_text(), HELP_TEXT)

    def test_the_numbers_behind_them(self):
        self.assertEqual(death_contract.fastest_decay_modifier(), 3.0)
        self.assertEqual(death_contract.shortest_keep_game_hours(), 96.0)

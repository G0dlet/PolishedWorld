"""
The weather takes a lean-to, and new sticks renew it. Shelter, Task RO-T3
(docs/PolishedWorld_Shelter_Decomposition.md, ROD4).

WHY THIS MODULE EXISTS
----------------------
No room is recycled, so a lean-to that stood for ever would fill the world. It
ends by the weather's clock, `world/decay.py`'s *exposed* counter, and anyone
may keep it up. `tests/test_lean_to.py` holds the building.

WHAT EACH TEST PUTS PRESSURE ON
-------------------------------
- The numbers, typed and not read from the module: 240 exposed hours, sagging
  from 80 and failing from 160.
- Which counter: rain wears it faster than the season alone, and summer faster
  than winter.
- One past its life keeps nobody dry and is in nobody's way, swept or not.
- Who ends it: an arrival, a look, `build lean-to`, and the rain that falls on
  a body that looks for shelter. Each time the room is told once, and there is
  one line in the log.
- The renewal: refused while it is sound, the whole price, and to its whole
  life and no longer. It is the same lean-to, so who is under it stays there.
- What costs nothing: a refusal, a work broken off, and one beaten to it.
- What changes in the minute: the old one falls, and a new one is built.
- A lean-to whose clock never started is read as new, and stops nobody.

The clock is pinned (`tests/test_decay.py`'s RecordMixin); an age is moved by
`decay.age_by`, and a pace is read with `at_hour`.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_lean_to_wear
"""

import json
import tempfile
from pathlib import Path
from unittest import mock

from django.test import override_settings
from evennia import create_object
from evennia.utils.test_resources import EvenniaCommandTest

from tests.test_client_state import _awake, _FakeReactor
from tests.test_lean_to import BEATEN, BUILT, SHORT, STANDS, WHOLE, _Build
from tests.test_shelter import UNDER_COVER
from typeclasses import shelter
from world import decay, timed_actions

FALLS = "The lean-to gives way, and the weather scatters what is left."
MENDING = "You begin to put new sticks in the lean-to."
MENDED = "You lash the last new stick in place, and the lean-to is sound again."
LEFT = "You leave the lean-to as it was; your sticks and fibres are untouched."
FAILED = "The sticks will not hold together. They and your fibres are untouched."

SOUND, SAGGING, FAILING = "a lean-to", "a sagging lean-to", "a failing lean-to"


class _Worn(_Build):
    """A lean-to nobody built, in the field, in the rain."""

    def lean_to(self, hours=0, room=None):
        thing = create_object(shelter.LeanTo, key="lean-to", location=room or self.field)
        if hours:
            decay.age_by(thing, hours)
        return thing

    def assertSeen(self, name):
        """A look at the room lists the lean-to by `name`, and by no other."""
        listed = next(line for line in self.type("look") if line.startswith("You see:"))
        self.assertEqual([one for one in (SOUND, SAGGING, FAILING) if one in listed], [name])

    def other(self):
        """char2 beside char1, with a player and an account to type by."""
        self.char2.location = self.field
        self._stack.enter_context(_awake(self.char2, mock.Mock()))
        return self.char2


class TestItsLife(_Worn, EvenniaCommandTest):
    def test_each_state_at_its_bounds(self):
        thing = self.lean_to()
        for hours, name, ended in (
                (0, SOUND, False), (79, SOUND, False), (1, SAGGING, False),
                (79, SAGGING, False), (1, FAILING, False), (79, FAILING, False)):
            decay.age_by(thing, hours)
            with self.subTest(age=decay.age(thing)):
                self.assertSeen(name)
                self.assertIs(thing.is_expired, ended)
                self.assertTrue(thing.stands)
        decay.age_by(thing, 1)
        self.assertTrue(thing.is_expired)
        self.assertFalse(thing.stands)

    def test_each_state_has_a_look_of_its_own(self):
        thing = self.lean_to()
        seen = []
        for _ in range(3):
            # The description; the line after it is who is under it (RO-T7).
            *_, desc, places = [line for line in self.type("look lean-to") if line.strip()]
            self.assertIn("There is room for two", places)
            seen.append(desc)
            decay.age_by(thing, 80)
        self.assertEqual(len(set(seen)), 3)
        for text in seen:
            self.assertFalse(any(char.isdigit() for char in text), text)
        self.assertNotIn("new", seen[0])
        self.assertIn("new sticks", seen[1])
        self.assertIn("new sticks", seen[2])

    def test_it_is_found_by_its_key_in_every_state(self):
        thing = self.lean_to(170)
        self.assertIs(self.char1.search("lean-to"), thing)

    def test_rain_and_season_wear_it(self):
        """Summer is 2 an hour and winter a half; the rain is half as much again."""
        now = 0
        for season, state, hours in (
                ("summer", "raining", 80), ("summer", "clear", 120), ("winter", "clear", 480)):
            with self.subTest(season=season, state=state):
                self.season = season
                self.script.set_weather(state)
                thing = self.lean_to()
                self.at_hour(now + hours - 1)
                self.assertFalse(thing.is_expired)
                now += hours
                self.at_hour(now)
                self.assertTrue(thing.is_expired)
                thing.delete()

    def test_one_that_is_built_starts_its_life(self):
        thing = self.built()
        self.assertEqual(decay.age(thing), 0)
        self.assertEqual(thing.db.decay["counter"], decay.EXPOSED)

    def test_the_age_is_stored_and_not_kept_in_memory(self):
        thing = self.lean_to(100)
        thing.nattributes.clear()
        thing.attributes.reset_cache()
        self.assertSeen(SAGGING)

    def test_one_whose_clock_never_started_reads_as_new(self):
        with mock.patch("world.decay.start", side_effect=RuntimeError), \
                mock.patch("typeclasses.shelter.logger.log_trace") as logged:
            thing = self.lean_to()
        logged.assert_called_once()
        self.assertIsNone(thing.db.decay)                       # receipt
        self.assertIs(shelter.over(self.char1), thing)
        decay.age_by(thing, 240)
        self.assertTrue(thing.is_expired)


class TestItsEnd(_Worn, EvenniaCommandTest):
    def test_an_arrival_ends_it(self):
        self.char1.location = self.cellar
        thing = self.lean_to(240)
        self.char1.account = self.account                       # an arrival is a player's
        self.lines.clear()
        self.char1.move_to(self.field)
        self.assertEqual(self.lines.count(FALLS), 1)
        self.assertIsNone(thing.pk)

    def test_the_sweep_leaves_one_that_stands(self):
        self.lean_to(239)
        self.assertEqual(self.field.sweep_expired(), 0)
        self.assertEqual(len(self.standing()), 1)

    def test_a_look_shows_it_and_then_it_falls_for_all_who_are_there(self):
        thing = self.lean_to(240)
        heard = self.heard_by(self.other())
        reactor = _FakeReactor()
        with mock.patch("typeclasses.shelter.delay", side_effect=reactor.delay):
            seen = self.type("look lean-to")
        self.assertIn(thing.DESCS[thing.FAILING], seen)
        self.assertEqual((seen.count(FALLS), heard), (0, []))
        self.lines.clear()
        reactor.run()
        self.assertEqual((self.lines, heard), ([FALLS], [FALLS]))
        self.assertIsNone(thing.pk)

    def test_a_look_at_one_that_stands_ends_nothing(self):
        thing = self.lean_to(239)
        with mock.patch("typeclasses.shelter.delay") as delay:
            self.type("look lean-to")
        delay.assert_not_called()
        self.assertTrue(thing.pk)

    def test_a_look_at_one_that_is_nowhere(self):
        thing = self.lean_to(240)
        thing.location = None
        self.assertIn(thing.DESCS[thing.FAILING], thing.return_appearance(self.char1))

    def test_the_rain_ends_it_over_whoever_sits_there(self):
        thing = self.lean_to(239)
        self.assertEqual(self.after(), UNDER_COVER)
        decay.age_by(thing, 1)
        self.lines.clear()
        self.assertEqual(self.after(), 10)
        self.assertEqual(self.lines.count(FALLS), 1)
        self.assertEqual(self.standing(), [])
        self.after()
        self.assertEqual(self.lines.count(FALLS), 1)

    def test_another_shelter_takes_whom_it_leaves(self):
        self.lean_to(240)
        other = self.shelter()
        self.assertIs(shelter.over(self.char1), other)
        self.assertEqual(self.standing(), [])

    def test_a_second_ending_is_nothing(self):
        thing = self.lean_to(240)
        self.assertTrue(thing.crumble())
        self.lines.clear()
        self.assertFalse(thing.crumble())
        self.assertEqual(self.lines, [])


class TestRenewed(_Worn, EvenniaCommandTest):
    def test_from_the_day_it_sags_to_its_whole_life(self):
        for hours in (80, 200):
            with self.subTest(hours=hours):
                thing = self.lean_to(hours)
                self.stock(sticks=7, fibres=5)
                call = self.begin()
                self.assertEqual(self.lines, [MENDING])
                self.assertEqual(call.args[0], 60)
                self.assertEqual(self.has(), (7, 5))
                self.assertEqual(self.finish(call), [MENDED])
                self.assertEqual((self.standing(), self.has()), ([thing], (1, 1)))
                self.assertEqual(decay.age(thing), 0)
                for left in [thing, *self.char1.contents]:
                    left.delete()

    def test_refused_while_it_is_sound(self):
        thing = self.lean_to(79)
        self.stock()
        self.assertIsNone(self.begin())
        self.assertEqual(self.lines, [STANDS])
        self.assertEqual((self.has(), decay.age(thing)), (WHOLE, 79))

    def test_too_few_sticks(self):
        thing = self.lean_to(80)
        self.stock(sticks=5)
        self.assertIsNone(self.begin())
        self.assertEqual(self.lines, [SHORT.format("one stick")])
        self.assertEqual((self.has(), decay.age(thing)), ((5, 4), 80))

    def test_broken_off_it_is_as_it_was(self):
        thing = self.lean_to(80)
        self.stock()
        call = self.begin()
        self.assertEqual(self.type("stop"), [LEFT])
        self.assertEqual(self.finish(call), [])
        self.assertEqual((self.has(), decay.age(thing)), (WHOLE, 80))

    def test_what_one_is_busy_with(self):
        self.lean_to(80)
        self.stock()
        self.begin()
        self.assertIsNone(self.begin())
        self.assertEqual(self.lines, ["You are already mending the lean-to."])

    def test_two_at_once_and_the_second_keeps_what_is_theirs(self):
        thing, other = self.lean_to(80), self.other()
        self.stock()
        self.stock(other)
        mine, theirs = self.begin(), self.begin(other)
        self.finish(theirs)
        self.assertEqual((self.has(other), decay.age(thing)), ((0, 0), 0))
        self.assertEqual(self.finish(mine), [BEATEN])
        self.assertEqual((self.standing(), self.has()), ([thing], WHOLE))

    def test_who_is_under_it_stays_and_the_one_who_mends_may_get_no_place(self):
        thing = self.lean_to(80)
        second, third = self.player("Second"), self.player("Third")
        for char in (second, third):
            shelter.over(char)
        self.stock()
        self.finish(self.begin())
        self.assertEqual(thing.under(), [second, third])

    def test_the_one_who_mends_takes_a_free_place(self):
        thing = self.lean_to(80)
        self.stock()
        self.finish(self.begin())
        self.assertEqual(thing.under(), [self.char1])

    def test_a_fault_costs_nothing(self):
        thing = self.lean_to(80)
        self.stock()
        call = self.begin()
        with mock.patch.object(shelter.LeanTo, "renew", side_effect=RuntimeError), \
                mock.patch("commands.shelter_commands.logger.log_trace") as logged:
            self.assertEqual(self.finish(call), [FAILED])
        logged.assert_called_once()
        self.assertEqual((self.has(), decay.age(thing)), (WHOLE, 80))
        self.assertIsNone(timed_actions.is_busy(self.char1))

    def test_what_the_room_reads(self):
        self.lean_to(80)
        lines = self.heard_by(self.other())
        self.stock()
        self.finish(self.begin())
        self.assertEqual(len(lines), 2)
        self.assertTrue(lines[0].endswith(" begins to put new sticks in the lean-to."), lines)
        self.assertTrue(lines[1].endswith(
            " lashes the last new stick in place, and the lean-to is sound again."), lines)

    def test_the_panel_is_told(self):
        """The name changes, and nothing has moved in the room."""
        self.lean_to(80)
        self.stock()
        call = self.begin()
        with mock.patch("typeclasses.shelter.client_state.push_room_soon") as pushed:
            self.finish(call)
        pushed.assert_called_once_with(self.field)


class TestOnePastItsLifeIsInNobodysWay(_Worn, EvenniaCommandTest):
    def test_a_new_one_is_built_where_it_stood(self):
        old = self.lean_to(240)
        self.stock()
        call = self.begin()
        self.assertEqual(self.lines, [FALLS, "You begin to build a lean-to."])
        self.assertIsNone(old.pk)
        self.assertEqual(self.finish(call), [BUILT])
        self.assertEqual((len(self.standing()), self.has()), (1, (0, 0)))

    def test_it_falls_while_it_is_mended(self):
        old = self.lean_to(239)
        self.stock()
        call = self.begin()
        decay.age_by(old, 1)
        self.assertEqual(self.finish(call), [FALLS, BUILT])
        (new,) = self.standing()
        self.assertIsNot(new, old)
        self.assertEqual((decay.age(new), self.has()), (0, (0, 0)))

    def test_one_who_builds_beside_one_that_sags_by_then_mends_it(self):
        self.stock()
        call = self.begin()
        thing = self.lean_to(80)
        self.assertEqual(self.finish(call), [MENDED])
        self.assertEqual((self.standing(), decay.age(thing)), ([thing], 0))


class TestTheLog(_Worn, EvenniaCommandTest):
    def setUp(self):
        super().setUp()
        self.dir = self._stack.enter_context(tempfile.TemporaryDirectory())
        self._stack.enter_context(override_settings(LOG_DIR=self.dir))

    def records(self):
        path = Path(self.dir) / "activity.jsonl"
        if not path.exists():
            return []
        return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]

    def test_the_end(self):
        thing = self.lean_to(240)
        dbref = thing.dbref
        self.assertEqual(self.field.sweep_expired(), 1)
        (line,) = self.records()
        self.assertEqual((line["kind"], line["actor"], line["room"]),
                         ("crumble", [dbref, "lean-to"], self.field.dbref))

    def test_the_renewal_is_a_craft_as_the_building_is(self):
        self.lean_to(80)
        self.stock()
        self.finish(self.begin())
        (line,) = self.records()
        self.assertEqual(
            (line["kind"], line["actor"], line["recipe"], line["consumed"], line["product"]),
            ("craft", [self.char1.dbref, self.char1.key], "lean-to",
             ["stick"] * 6 + ["plant fiber"] * 4, ["lean-to"]))

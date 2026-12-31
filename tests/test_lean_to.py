"""
`build lean-to`: six sticks and four plant fibres become a shelter with two
places. Shelter, Task RO-T2 (docs/PolishedWorld_Shelter_Decomposition.md, ROD3,
ROD8).

WHY THIS MODULE EXISTS
----------------------
It is the first act that both takes time and leaves a thing in the room, so
two can be at it at once and only one of them can have it. What it costs is
asked twice, when the work begins and when it ends, and is spent once, at the
end, after the lean-to is there.

WHAT EACH TEST PUTS PRESSURE ON
-------------------------------
- The price, typed and not read from the module: six and four, loose in the
  hands, and what a body has more than that is left to it.
- Every refusal says why, begins nothing and spends nothing.
- Whatever breaks the minute off -- a walk, `stop`, a blow, a death, a logout
  -- costs nothing, and the late callback makes nothing.
- What has changed in the minute counts: a stick dropped, another lean-to, a
  roof over the room, and a making that fails.
- The lean-to: two dry and the third not, the builder first, and it cannot be
  picked up.
- What the room reads and what the log holds.

THE MINUTE IS DRIVEN BY HAND
----------------------------
`world.timed_actions.delay` is patched for the whole test. `begin()` types the
command and keeps the scheduled call, and `finish()` runs it, so the callback
and its marker are the real ones.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_lean_to
"""

import json
import tempfile
from pathlib import Path
from unittest import mock

from django.test import override_settings
from evennia.prototypes.spawner import spawn
from evennia.utils.ansi import strip_ansi
from evennia.utils.test_resources import EvenniaCommandTest

from tests.test_client_state import _awake
from tests.test_shelter import UNDER_COVER, _Shelter
from typeclasses import shelter
from world import fight, timed_actions

BEGUN = "You begin to build a lean-to."
BUILT = "You lash the last stick in place, and the lean-to stands."
SHORT = "You need six sticks and four plant fibres to build a lean-to. You are {} short."
ROOFED = "You are under a roof already."
STANDS = "A lean-to already stands here, and it needs no new sticks yet."
BEATEN = ("Someone else was done here first. "
          "Your sticks and fibres are untouched.")
BROKEN_OFF = "You leave the lean-to unbuilt; your sticks and fibres are untouched."
FAILED = "The sticks will not hold together. They and your fibres are untouched."
ALONE = "Type build lean-to on its own."
NOT_TAKEN = "A lean-to stays where it was built."

WHOLE = (6, 4)


class _Build(_Shelter):
    """char1 stands in the field in the rain, with a player and nothing in hand."""

    def setUp(self):
        super().setUp()
        self.delay = self._stack.enter_context(mock.patch("world.timed_actions.delay"))

    def stock(self, char=None, sticks=6, fibres=4):
        for thing in spawn(*["stick"] * sticks, *["plant_fiber"] * fibres):
            thing.location = char or self.char1

    def has(self, char=None):
        """(sticks, fibres) `char` carries loose."""
        tags = [thing.tags.get(category="crafting_material")
                for thing in (char or self.char1).contents]
        return tags.count("stick"), tags.count("fiber")

    def standing(self, room=None):
        return [thing for thing in (room or self.field).contents if thing.key == "lean-to"]

    def begin(self, char=None):
        """`char` types the command; the call it scheduled, or None."""
        self.delay.reset_mock()
        if char is None or char is self.char1:
            self.type("build lean-to")
        else:
            char.execute_cmd("build lean-to")
        return self.delay.call_args

    def finish(self, call):
        """The minute has passed; every line char1 got from it."""
        self.lines.clear()
        _seconds, callback, *args = call.args
        callback(*args)
        return list(self.lines)

    def built(self):
        self.stock()
        self.finish(self.begin())
        (thing,) = self.standing()
        return thing

    def heard_by(self, char):
        """A list that fills with every line `char` gets."""
        lines = []

        def hear(text=None, **kwargs):
            if text:
                body = text[0] if isinstance(text, tuple) else text
                lines.extend(strip_ansi(str(body)).splitlines())

        self._stack.enter_context(mock.patch.object(char, "msg", side_effect=hear))
        return lines


class TestBuilding(_Build, EvenniaCommandTest):
    def test_six_sticks_and_four_fibres(self):
        self.stock(sticks=8, fibres=5)
        call = self.begin()
        self.assertEqual(self.lines, [BEGUN])
        self.assertEqual(call.args[0], 60)
        self.assertEqual((self.standing(), self.has()), ([], (8, 5)))
        self.assertEqual(self.finish(call), [BUILT])
        self.assertEqual((len(self.standing()), self.has()), (1, (2, 1)))
        self.assertIsNone(timed_actions.is_busy(self.char1))

    def test_other_ways_to_write_it(self):
        self.stock()
        for text in ("build lean to", "build leanto", "BUILD LEAN-TO"):
            with self.subTest(text=text):
                self.assertEqual(self.type(text), [BEGUN])
                timed_actions.interrupt(self.char1)

    def test_what_the_room_reads(self):
        self.char2.location = self.field
        lines = self.heard_by(self.char2)
        self.built()
        self.assertEqual(len(lines), 2)
        self.assertTrue(lines[0].endswith(" begins to build a lean-to."), lines)
        self.assertTrue(
            lines[1].endswith(" lashes the last stick in place, and the lean-to stands."), lines)

    def test_in_fair_weather_too(self):
        self.script.set_weather("clear")
        self.assertTrue(self.built())


class TestRefused(_Build, EvenniaCommandTest):
    def assertRefused(self, line, command="build lean-to"):
        before = self.has()
        self.delay.reset_mock()
        self.assertEqual(self.type(command), [line] if line else [])
        self.delay.assert_not_called()
        self.assertIsNone(timed_actions.is_busy(self.char1))
        self.assertEqual(self.has(), before)

    def test_too_few_of_either_says_how_many(self):
        for sticks, fibres, missing in (
                (5, 4, "one stick"), (6, 3, "one fibre"), (4, 4, "two sticks"),
                (6, 0, "four fibres"), (3, 3, "three sticks and one fibre"),
                (0, 0, "six sticks and four fibres")):
            with self.subTest(sticks=sticks, fibres=fibres):
                self.stock(sticks=sticks, fibres=fibres)
                self.assertRefused(SHORT.format(missing))
                for thing in list(self.char1.contents):
                    thing.delete()

    def test_what_lies_in_a_sack_or_on_the_ground_is_not_at_hand(self):
        self.stock()
        (sack,) = self.give("sack")
        self.carried("stick")[0].location = sack
        self.carried("fiber")[0].location = self.field
        self.assertRefused(SHORT.format("one stick and one fibre"))

    def test_under_a_roof(self):
        self.stock()
        self.char1.location = self.cellar
        self.assertRefused(ROOFED)

    def test_where_one_stands(self):
        self.built()
        self.stock()
        self.assertRefused(STANDS)

    def test_another_shelter_is_no_hindrance(self):
        self.shelter()
        self.stock()
        self.assertIsNotNone(self.begin())

    def test_words_after_the_command(self):
        self.stock()
        self.assertRefused(ALONE, "build lean-to here")

    def test_a_body_that_can_do_nothing(self):
        self.stock()
        with mock.patch.object(self.char1, "refuse_if_collapsed", return_value=True):
            self.assertRefused(None)
        with mock.patch("world.wounds.out_of_the_fight", return_value=True):
            self.assertRefused("You are bleeding too fast for that.")

    def test_a_body_that_is_busy(self):
        self.stock()
        self.begin()
        self.assertIsNone(self.begin())
        self.assertEqual(self.lines, ["You are already building a lean-to."])


class TestBrokenOff(_Build, EvenniaCommandTest):
    def assertNothingCame(self, call):
        self.assertIsNone(timed_actions.is_busy(self.char1))
        self.assertEqual(self.finish(call), [])
        self.assertEqual((self.standing(), self.standing(self.cellar)), ([], []))
        self.assertEqual(self.has(), WHOLE)

    def setUp(self):
        super().setUp()
        self.stock()
        self.call_ = self.begin()
        self.assertIsNotNone(self.call_)                        # receipt
        self.lines.clear()

    def test_a_walk(self):
        self.char1.move_to(self.cellar)
        self.assertIn(BROKEN_OFF, self.lines)
        self.assertNothingCame(self.call_)

    def test_stop(self):
        self.assertEqual(self.type("stop"), [BROKEN_OFF])
        self.assertNothingCame(self.call_)

    def test_a_blow(self):
        fight._surprise(self.char1, fight.EVADE)
        self.assertIn(BROKEN_OFF, self.lines)
        self.assertNothingCame(self.call_)

    def test_a_logout(self):
        with mock.patch.object(self.char1.sessions, "count", return_value=0):
            self.assertEqual(self.finish(self.call_), [])
        self.assertNothingCame(self.call_)

    def test_the_first_minute_does_not_end_the_second_try(self):
        self.type("stop")
        second = self.begin()
        self.finish(self.call_)
        self.assertEqual((self.standing(), self.has()), ([], WHOLE))
        self.assertEqual(self.finish(second), [BUILT])


class TestWhatChangedInTheMinute(_Build, EvenniaCommandTest):
    def test_two_build_and_the_second_keeps_what_is_theirs(self):
        other = self.char2                                      # has an account to type by
        other.location = self.field
        self._stack.enter_context(_awake(other, mock.Mock()))
        self.stock()
        self.stock(other)
        mine, theirs = self.begin(), self.begin(other)
        self.finish(theirs)
        self.assertEqual(self.has(other), (0, 0))
        self.assertEqual(self.finish(mine), [BEATEN])
        self.assertEqual((len(self.standing()), self.has()), (1, WHOLE))

    def test_a_stick_is_gone(self):
        self.stock()
        call = self.begin()
        self.carried("stick")[0].location = self.field
        self.assertEqual(self.finish(call), [SHORT.format("one stick")])
        self.assertEqual((self.standing(), self.has()), ([], (5, 4)))

    def test_other_sticks_will_do(self):
        self.stock()
        call = self.begin()
        for stick in self.carried("stick"):
            stick.delete()
        self.stock(sticks=6, fibres=0)
        self.assertEqual(self.finish(call), [BUILT])

    def test_the_room_has_got_a_roof(self):
        self.stock()
        call = self.begin()
        self.field.db.is_indoor = True
        self.assertEqual(self.finish(call), [ROOFED])
        self.assertEqual((self.standing(), self.has()), ([], WHOLE))

    def test_a_making_that_fails(self):
        self.stock()
        call = self.begin()
        with mock.patch("commands.shelter_commands.create_object", side_effect=RuntimeError), \
                mock.patch("commands.shelter_commands.logger.log_trace") as logged:
            self.assertEqual(self.finish(call), [FAILED])
        logged.assert_called_once()
        self.assertEqual((self.standing(), self.has()), ([], WHOLE))
        self.assertIsNone(timed_actions.is_busy(self.char1))


class TestTheLeanTo(_Build, EvenniaCommandTest):
    def test_two_are_dry_and_the_third_is_not(self):
        thing = self.built()
        second, third = self.player("Second"), self.player("Third")
        self.assertIs(shelter.over(second), thing)
        self.assertIsNone(shelter.over(third))
        self.assertEqual(self.after(), UNDER_COVER)

    def test_the_builder_has_the_first_place(self):
        second, third = self.player("Second"), self.player("Third")
        thing = self.built()
        self.assertEqual(thing.under(), [self.char1])
        self.assertIsNotNone(shelter.over(second))
        self.assertIsNone(shelter.over(third))
        self.assertIs(shelter.over(self.char1), thing)

    def test_a_builder_who_has_a_place_gets_no_second(self):
        other = self.shelter()
        self.assertIs(shelter.over(self.char1), other)
        self.assertEqual(self.built().under(), [])

    def test_it_is_not_picked_up(self):
        thing = self.built()
        self.assertFalse(self.char1.is_superuser)               # receipt
        self.assertEqual(self.type("get lean-to"), [NOT_TAKEN])
        self.assertIs(thing.location, self.field)

    def test_a_look_finds_it(self):
        self.built()
        for name in ("lean-to", "lean to", "leanto"):
            with self.subTest(name=name):
                self.assertIn("lashed with plant fibre", " ".join(self.type(f"look {name}")))


class TestTheLog(_Build, EvenniaCommandTest):
    def test_one_line_for_the_building_and_none_for_the_beginning(self):
        folder = self._stack.enter_context(tempfile.TemporaryDirectory())
        self._stack.enter_context(override_settings(LOG_DIR=folder))
        self.stock()
        call = self.begin()
        path = Path(folder) / "activity.jsonl"
        self.assertFalse(path.exists())
        self.finish(call)
        (line,) = [json.loads(row) for row in path.read_text(encoding="utf-8").splitlines()]
        self.assertEqual(
            (line["kind"], line["actor"], line["room"], line["recipe"], line["consumed"],
             line["product"], line["duration"]),
            ("craft", [self.char1.dbref, self.char1.key], self.field.dbref, "lean-to",
             ["stick"] * 6 + ["plant fiber"] * 4, ["lean-to"], 60))

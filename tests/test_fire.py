"""
The fire (Food Decomposition FO-T10; FOD6, Cooking CP1-CP3).

`build fire` lays two lengths of wood and lights them with a flint; `feed
fire` adds one; the fire burns down on the game's clock with no ticker, and
rain or snow over an outdoor fire puts it out for good.

The game's clock is pinned as `tests/test_decay.py` pins it (`RecordMixin`:
room1 is a summer field, outdoors; room2 a cellar), and a fire is burned down
with `fire.burn_by`, the one expression the in-game protocol uses too. The
commands are typed through `execute_cmd`, so a command that is not in the
character's set fails here, and each test reads every line the caller got.

- TestBuilding -- two lengths spent and the flint kept (FOM40, FOM45); one
  length, none, or no flint is a refusal that spends nothing; a flint lying
  on the floor is no flint; wood in a sack is not at hand; a second fire in
  the room (FOM44); rain and snow outdoors, and neither in a cellar; a
  collapsed body builds nothing; a fire that cannot be made keeps the wood.
- TestFeeding -- a length is two hours; the cap at the last length that fits
  and past it (FOM42), later too when an hour has burned (FOM66); nothing to
  feed it with; no fire; a cold one.
- TestHowItReads -- the four words at their bounds, in the room's list and in
  the browser's; it is found by them; what a look says; it cannot be picked
  up; every change is pushed to the browser.
- TestRain -- the weather that turns puts the fire out, after the rain's own
  line, by the script's wake (FOM67, FOM71) and the admin's command (FOM68); an
  indoor fire burns on (FOM41); a reading catches what the turn missed, and
  fair weather does not light it again (FOM43); fog does nothing; a fault in
  one fire leaves the others read.
- TestColdAsh -- six hours cold it is swept (FOM69), and not before; a look
  ends it with a line; a cold fire is lit again in its place for two new
  lengths, is the same fire, and forgets the rain (FOM72).
- TestTheLog -- a `craft` line for the build, a `consume` line for a feed, a
  `crumble` line that says whether the rain took it and how much burning was
  lost (FOM70).
"""

import json
import tempfile
from pathlib import Path
from unittest import mock

from django.test import override_settings
from evennia import create_object
from evennia.prototypes.spawner import spawn
from evennia.utils.ansi import strip_ansi
from evennia.utils.test_resources import EvenniaCommandTest

from tests.test_decay import RecordMixin
from typeclasses import fire as fires
from typeclasses.fire import Fire
from world import client_state

BUILT = "You build a fire and strike a flint until it catches."
RELIT = "You lay new wood on the cold ash and strike a flint until it catches."
FED = "You lay a length of wood on the fire."
NO_WOOD = "You need two lengths of wood to build a fire, and you carry none."
ONE_WOOD = "You need two lengths of wood to build a fire, and you carry only one."
NO_FLINT = "You need a flint to light a fire with."
SECOND = "A fire already burns here. You can feed it."
IN_RAIN = "The wood will not catch in this rain."
IN_SNOW = "The wood will not catch in this snow."
NOTHING_TO_FEED = "You have no wood to feed it with."
FULL = "The fire has all the wood it can take for now."
NO_FIRE = "There is no fire here."
COLD = "The fire here is cold. Build it again to light it."
RAIN_TAKES_IT = "The rain beats down on the fire and puts it out."
SNOW_TAKES_IT = "The snow smothers the fire."
VERY_COLD = "You are shivering, and you cannot stop."
SCATTERED = "The cold ash of a fire has scattered."
NOT_TAKEN = "A fire stays where it was built."

BLAZING, LOW, EMBERS, ASH = (
    "a blazing fire", "a fire burning low", "a bed of embers", "a patch of cold ash")


class FireMixin(RecordMixin):
    """char1 stands in the summer field, under a clear sky, with nothing."""

    def setUp(self):
        super().setUp()
        self.char1.location = self.field
        self.lines = []
        real = self.char1.msg

        def hear(text=None, **kwargs):
            if text:
                body = text[0] if isinstance(text, tuple) else text
                self.lines.extend(strip_ansi(str(body)).splitlines())
            return real(text=text, **kwargs)

        self._stack.enter_context(mock.patch.object(self.char1, "msg", side_effect=hear))

    def give(self, *protos):
        things = spawn(*protos)
        for thing in things:
            thing.location = self.char1
        return things

    def type(self, command):
        """Type `command`; every line the caller got from it."""
        self.lines.clear()
        self.char1.execute_cmd(command)
        return list(self.lines)

    def carried(self, tag):
        return [o for o in self.char1.contents if o.tags.has(tag, category="crafting_material")]

    def here(self):
        return [o for o in self.char1.location.contents if isinstance(o, Fire)]

    def lit(self, hours=4, room=None):
        """A fire with `hours` left in `room`, made without the commands."""
        room = room or self.char1.location
        fire = create_object(Fire, key="fire", location=room)
        fire.burns_until = self.now + int(hours * 3600)
        return fire


class TestBuilding(FireMixin, EvenniaCommandTest):
    def assertRefused(self, line, wood, flint=1):
        self.assertEqual(self.type("build fire"), [line])
        self.assertEqual(self.here(), [])
        self.assertEqual((len(self.carried("wood")), len(self.carried("flint"))), (wood, flint))

    def test_two_lengths_and_a_flint(self):
        self.give("wood", "wood", "wood", "flint")
        self.assertEqual(self.type("build fire"), [BUILT])
        (fire,) = self.here()
        self.assertTrue(fire.is_lit)
        self.assertEqual(fire.hours_left, 4)
        self.assertEqual((len(self.carried("wood")), len(self.carried("flint"))), (1, 1))

    def test_the_room_reads_it(self):
        self.give("wood", "wood", "flint")
        self.char2.location = self.field
        with mock.patch.object(self.char2, "msg") as heard:
            self.type("build fire")
        said = " ".join(str(c) for c in heard.call_args_list)
        self.assertIn("builds a fire and strikes a flint until it catches.", said)

    def test_one_length_and_none(self):
        self.give("flint")
        self.assertRefused(NO_WOOD, wood=0)
        self.give("wood")
        self.assertRefused(ONE_WOOD, wood=1)

    def test_no_flint(self):
        self.give("wood", "wood")
        self.assertRefused(NO_FLINT, wood=2, flint=0)

    def test_what_lies_on_the_floor_or_in_a_sack_is_not_at_hand(self):
        self.give("wood", "wood")
        (flint,) = spawn("flint")
        flint.location = self.field
        self.assertRefused(NO_FLINT, wood=2, flint=0)
        flint.location = self.char1
        (sack,) = self.give("sack")
        self.carried("wood")[0].location = sack
        self.assertRefused(ONE_WOOD, wood=1)

    def test_a_club_is_not_firewood(self):
        self.give("club", "club", "flint")
        self.assertRefused(NO_WOOD, wood=0)

    def test_a_second_fire(self):
        self.give("wood", "wood", "flint")
        fire = self.lit()
        self.assertEqual(self.type("build fire"), [SECOND])
        self.assertEqual(self.here(), [fire])
        self.assertEqual(len(self.carried("wood")), 2)

    def test_rain_and_snow_outdoors(self):
        self.give("wood", "wood", "flint")
        for state, line in (("raining", IN_RAIN), ("snowing", IN_SNOW)):
            with self.subTest(state=state):
                self.script.set_weather(state)
                self.assertRefused(line, wood=2)

    def test_fog_is_no_hindrance(self):
        self.give("wood", "wood", "flint")
        self.script.set_weather("foggy")
        self.assertEqual(self.type("build fire"), [BUILT])

    def test_rain_over_a_cellar(self):
        self.give("wood", "wood", "flint")
        self.script.set_weather("raining")
        self.char1.location = self.cellar
        self.assertEqual(self.type("build fire"), [BUILT])
        self.assertTrue(self.here()[0].is_lit)

    def test_a_collapsed_body_builds_and_feeds_nothing(self):
        self.give("wood", "wood", "wood", "flint")
        self.lit()
        with mock.patch.object(self.char1, "refuse_if_collapsed", return_value=True):
            self.assertEqual(self.type("build fire"), [])
            self.assertEqual(self.type("feed fire"), [])
        self.assertEqual(len(self.carried("wood")), 3)

    def test_a_fire_that_cannot_be_made_keeps_the_wood(self):
        self.give("wood", "wood", "flint")
        with mock.patch("commands.fire_commands.create_object", side_effect=RuntimeError), \
                mock.patch("commands.fire_commands.logger.log_trace") as logged:
            self.assertEqual(self.type("build fire"), ["The wood will not catch."])
        logged.assert_called_once()
        self.assertEqual(len(self.carried("wood")), 2)

    def test_words_after_the_command(self):
        self.give("wood", "wood", "wood", "flint")
        self.assertEqual(self.type("build fire here"), ["Type build fire on its own."])
        self.assertEqual(self.here(), [])
        fire = self.lit()
        self.assertEqual(
            self.type("feed fire 3"),
            ["Type feed fire on its own. It adds one length of wood each time."])
        self.assertEqual(fire.hours_left, 4)


class TestFeeding(FireMixin, EvenniaCommandTest):
    def test_a_length_is_two_hours(self):
        self.give("wood", "wood")
        fire = self.lit(1)
        self.assertEqual(self.type("feed fire"), [FED])
        self.assertEqual(fire.hours_left, 3)
        self.assertEqual(len(self.carried("wood")), 1)

    def test_to_the_cap_and_past_it(self):
        self.give(*["wood"] * 7, "flint")
        self.type("build fire")
        (fire,) = self.here()
        for _ in range(4):
            self.assertEqual(self.type("feed fire"), [FED])
        self.assertEqual(fire.hours_left, 12)
        self.assertEqual(self.type("feed fire"), [FULL])
        self.assertEqual(fire.hours_left, 12)
        self.assertEqual(len(self.carried("wood")), 1)

    def test_a_length_that_would_not_all_fit_is_not_spent(self):
        self.give("wood")
        fire = self.lit(12)
        fires.burn_by(fire, 1)
        self.assertEqual(self.type("feed fire"), [FULL])
        self.assertEqual(len(self.carried("wood")), 1)
        fires.burn_by(fire, 1)
        self.assertEqual(self.type("feed fire"), [FED])
        self.assertEqual(fire.hours_left, 12)

    def test_two_feed_it_and_both_count(self):
        self.give("wood")
        other = spawn("wood")[0]
        self.char2.location = self.field
        other.location = self.char2
        fire = self.lit(1)
        self.type("feed fire")
        self.char2.execute_cmd("feed fire")
        self.assertEqual(fire.hours_left, 5)

    def test_nothing_to_feed_it_with(self):
        fire = self.lit()
        self.assertEqual(self.type("feed fire"), [NOTHING_TO_FEED])
        self.assertEqual(fire.hours_left, 4)

    def test_no_fire_and_a_cold_one(self):
        self.give("wood")
        self.assertEqual(self.type("feed fire"), [NO_FIRE])
        fire = self.lit(1)
        fires.burn_by(fire, 1)
        self.assertEqual(self.type("feed fire"), [COLD])
        self.assertFalse(fire.is_lit)
        self.assertEqual(len(self.carried("wood")), 1)


class TestHowItReads(FireMixin, EvenniaCommandTest):
    def test_the_four_words_at_their_bounds(self):
        fire = self.lit(4)
        minute = 1 / 60
        for hours, word in (
            (4, BLAZING), (2 + minute, BLAZING), (2, LOW), (0.5, LOW),
            (0.5 - minute, EMBERS), (minute, EMBERS), (0, ASH), (-5, ASH),
        ):
            with self.subTest(hours=hours):
                fire.burns_until = self.now + round(hours * 3600)
                self.assertIn(word, strip_ansi(self.field.get_display_things(self.char1)))
                self.assertIn(word, client_state.room_snapshot(self.field, self.char1)["things"])
                self.assertEqual(fire.is_lit, hours > 0)

    def test_it_is_found_by_what_the_room_calls_it(self):
        fire = self.lit(4)
        for hours, name in ((4, "fire"), (0.25, "embers"), (0, "ash"), (0, "fire")):
            with self.subTest(name=name, hours=hours):
                fire.burns_until = self.now + round(hours * 3600)
                self.type("look")
                self.assertIn(Fire.DESCS[fire.word], self.type(f"look {name}"))

    def test_a_look_says_how_it_stands_and_no_number(self):
        fire = self.lit(4)
        seen = set()
        for hours in (4, 2, 0.25, 0):
            fire.burns_until = self.now + round(hours * 3600)
            text = "\n".join(self.type("look fire")).replace(f"(#{fire.id})", "")
            self.assertNotRegex(text, r"\d")
            seen.add(text)
        self.assertEqual(len(seen), 4)

    def test_a_look_at_one_the_rain_put_out_says_so(self):
        fire = self.lit()
        self.assertNotIn("put it out", " ".join(self.type("look fire")))
        self.script.set_weather("raining")
        self.assertIn("The rain put it out.", self.type("look fire"))
        self.script.set_weather("clear")
        self.assertIn("The rain put it out.", self.type("look fire"))
        self.assertFalse(fire.is_lit)

    def test_it_is_not_picked_up(self):
        fire = self.lit()
        self.assertEqual(self.type("get fire"), [NOT_TAKEN])
        self.assertEqual(fire.location, self.field)

    def test_every_change_reaches_the_browser(self):
        self.give(*["wood"] * 5, "flint")
        with mock.patch("world.client_state.push_room_soon") as push:
            self.type("build fire")
            (fire,) = self.here()
            push.assert_called_with(self.field)
            push.reset_mock()
            self.type("feed fire")
            push.assert_called_with(self.field)
            push.reset_mock()
            self.script.db.current_weather = "raining"
            fires.read_all()
            push.assert_called_with(self.field)
        self.assertFalse(fire.is_lit)


class TestRain(FireMixin, EvenniaCommandTest):
    def test_the_command_puts_it_out_after_the_rains_own_line(self):
        fire = self.lit()

        def rain(state):
            self.char1.msg("Rain begins to fall.")

        self.char1.permissions.add("Builder")
        with mock.patch("commands.admin_commands.broadcast_weather_change", side_effect=rain):
            lines = self.type("weather raining")
        self.assertEqual(
            lines, ["Rain begins to fall.", RAIN_TAKES_IT, "Weather set to: raining"])
        self.assertFalse(fire.is_lit)

    def test_the_wake_puts_it_out_after_the_rains_own_line(self):
        fire = self.lit()

        def rain(state):
            self.char1.msg("Rain begins to fall.")

        self.lines.clear()
        with mock.patch("world.weather.roll_weather", return_value="raining"), \
                mock.patch("world.weather.broadcast_weather_change", side_effect=rain):
            self.script.at_repeat()
        self.assertEqual(self.lines, ["Rain begins to fall.", RAIN_TAKES_IT])
        self.assertFalse(fire.is_lit)

    def test_snow_has_a_line_of_its_own(self):
        fire = self.lit()
        self.script.set_weather("snowing")
        self.lines.clear()
        fires.read_all()
        # The snow is cold, and char1 wears nothing (Cold and Heat TH-T4).
        self.assertEqual(self.lines, [SNOW_TAKES_IT, VERY_COLD])
        self.assertFalse(fire.is_lit)
        self.lines.clear()
        fires.read_all()
        self.assertEqual(self.lines, [])

    def test_a_cold_fire_is_not_put_out_again(self):
        fire = self.lit(1)
        fires.burn_by(fire, 2)
        self.script.set_weather("raining")
        self.lines.clear()
        fires.read_all()
        self.assertEqual(self.lines, [])
        self.assertNotIn("The rain put it out.", self.type("look fire"))

    def test_an_indoor_fire_burns_on(self):
        fire = self.lit(room=self.cellar)
        self.script.set_weather("raining")
        fires.read_all()
        self.assertTrue(fire.is_lit)
        self.assertEqual(fire.hours_left, 4)

    def test_fog_does_nothing(self):
        fire = self.lit()
        self.script.set_weather("foggy")
        fires.read_all()
        self.assertTrue(fire.is_lit)

    def test_a_reading_in_the_rain_is_for_good(self):
        fire = self.lit()
        self.script.set_weather("raining")   # and no walk: the turn missed it
        self.assertFalse(fire.is_lit)
        self.script.set_weather("clear")
        self.assertFalse(fire.is_lit)
        self.assertEqual(fire.hours_left, 0)

    def test_a_fault_in_one_fire_leaves_the_others_read(self):
        one, two = self.lit(), self.lit(room=self.field)
        self.script.set_weather("raining")
        real = Fire.read

        def read(fire):
            if fire == one:
                raise RuntimeError
            return real(fire)

        with mock.patch.object(Fire, "read", read), \
                mock.patch("typeclasses.fire.logger.log_trace") as logged:
            fires.read_all()
        logged.assert_called_once()
        self.assertEqual(two.burns_until, self.now)


class TestColdAsh(FireMixin, EvenniaCommandTest):
    def test_six_hours_cold_it_is_swept_and_not_before(self):
        fire = self.lit(1)
        fires.burn_by(fire, 6.9)
        self.assertEqual(self.field.sweep_expired(), 0)
        fires.burn_by(fire, 0.1)
        self.lines.clear()
        self.assertEqual(self.field.sweep_expired(), 1)
        self.assertEqual(self.lines, [SCATTERED])
        self.assertEqual(self.here(), [])

    def test_one_the_rain_put_out_is_cold_from_then(self):
        fire = self.lit(12)
        self.script.set_weather("raining")
        fires.read_all()
        fires.burn_by(fire, 5.9)
        self.assertFalse(fire.is_expired)
        fires.burn_by(fire, 0.1)
        self.assertTrue(fire.is_expired)

    def test_a_look_ends_it(self):
        fire = self.lit(1)
        fires.burn_by(fire, 7)
        self.assertEqual(self.type("look fire"), [SCATTERED])
        self.assertEqual(self.here(), [])
        self.assertIsNone(fire.pk)
        self.assertFalse(fire.crumble())

    def test_a_cold_fire_is_lit_again(self):
        self.give("wood", "wood", "wood", "flint")
        fire = self.lit(4)
        self.script.set_weather("raining")
        fires.read_all()
        self.assertEqual(self.type("build fire"), [IN_RAIN])
        self.script.set_weather("clear")
        self.assertEqual(self.type("build fire"), [RELIT])
        self.assertEqual(self.here(), [fire])
        self.assertEqual(fire.hours_left, 4)
        self.assertEqual(len(self.carried("wood")), 1)
        fires.burn_by(fire, 4)
        self.assertNotIn("The rain put it out.", self.type("look fire"))


class TestTheLog(FireMixin, EvenniaCommandTest):
    def setUp(self):
        super().setUp()
        self.dir = self._stack.enter_context(tempfile.TemporaryDirectory())
        self._stack.enter_context(override_settings(LOG_DIR=self.dir))

    def records(self):
        path = Path(self.dir) / "activity.jsonl"
        if not path.exists():
            return []
        return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]

    def test_a_build_and_a_feed(self):
        self.give("wood", "wood", "wood", "flint")
        self.type("build fire")
        self.type("feed fire")
        self.type("feed fire")   # refused: nothing left to feed it with
        build, feed = self.records()
        self.assertEqual(
            (build["kind"], build["actor"], build["recipe"], build["consumed"], build["product"]),
            ("craft", [self.char1.dbref, self.char1.key], "fire",
             ["length of wood"] * 2, ["fire"]))
        self.assertEqual(
            (feed["kind"], feed["actor"], feed["verb"], feed["item"]),
            ("consume", [self.char1.dbref, self.char1.key], "feed", "length of wood"))

    def test_the_end_says_what_the_rain_took(self):
        wet, dry = self.lit(5), self.lit(3)
        fires.burn_by(dry, 3)
        ids = [wet.dbref, dry.dbref]
        self.script.set_weather("raining")
        fires.read_all()
        for fire in (wet, dry):
            fires.burn_by(fire, 6)
        self.assertEqual(self.field.sweep_expired(), 2)
        self.assertEqual(
            [(r["kind"], r["actor"], r["room"], r["put_out_by"], r["hours_lost"])
             for r in self.records()],
            [("crumble", [ids[0], "fire"], self.field.dbref, "raining", 5),
             ("crumble", [ids[1], "fire"], self.field.dbref, None, 0)])

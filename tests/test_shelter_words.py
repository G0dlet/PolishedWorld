"""
A shelter says who is under it, and why one is not. Shelter, Task RO-T7
(docs/PolishedWorld_Shelter_Decomposition.md, ROD1; OQ-RO4).

WHY THIS MODULE EXISTS
----------------------
A place is taken by itself, by a body that something falls on. So nothing a
player typed told them whether they had one, who had, or why they were wet
beside a tent. Three things answer now: a look at the shelter, a line from the
survival tick, and `help shelter`.

WHAT EACH TEST PUTS PRESSURE ON
-------------------------------
- The look: nobody, oneself, another and both; full and not; a statue that had
  a place; each reader by their own names; in clear weather the same words.
- What of it is the tent's: the place that is kept for whoever pitched it, and
  whether the reader is let in.
- That a look only reads. It gives no place, and takes none from one who has
  gone out and comes back.
- One that no longer stands has no places to tell of.
- The tick's line: before the wet's, once and not at every tick, and not when
  the weather has cleared in between; again after a walk, a login and a place,
  and when the answer is another. The full shelter comes before the closed one.
- `help shelter`: its aliases, its places from the classes, no other number and
  no promise of warmth.
- `repair` and the tent's description, which said what was not so.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_shelter_words
"""

import re
from unittest import mock

from evennia.commands.default.help import CmdHelp
from evennia.utils.ansi import strip_ansi
from evennia.utils.test_resources import EvenniaCommandTest, EvenniaTest

from commands.default_cmdsets import CharacterCmdSet
from commands.repair_commands import CmdRepair
from tests.test_tent_wear import SPENT, _Weathered
from tests.test_wet import DAMP, WET
from typeclasses import shelter
from typeclasses.shelter import LeanTo, Tent
from world import wet

FULL_LEAN_TO = "There is no room left under the lean-to."
FULL_TENT = "There is no room left in the tent."
CLOSED = "The tent keeps the weather off those who are invited, and you are not."
ANSWERS = (FULL_LEAN_TO, FULL_TENT, CLOSED)
IS_PITCHED = "The tent is pitched. It must be taken down before it can be mended."


class _Words(_Weathered):
    """char1 in the field in the rain; others by a description of their own."""

    def person(self, sdesc):
        char = self.player(sdesc.replace(" ", ""))
        char.sdesc.add(sdesc)
        return char

    def lean_to(self):
        return self.create(LeanTo)

    def create(self, cls):
        from evennia import create_object

        return create_object(cls, key="lean-to", location=self.field)

    def seen(self, thing, by=None):
        """What a look at `thing` says to `by`, as plain text."""
        return strip_ansi(thing.return_appearance(by or self.char1))

    def tick(self, char=None):
        """One tick of the wet for char1; the lines it gave."""
        self.lines.clear()
        wet.advance(char or self.char1)
        return [strip_ansi(line) for line in self.lines]

    def answers(self):
        """What a tick says of the shelters, and nothing of the wet."""
        return [line for line in self.tick() if line in ANSWERS]

    def let_in(self, tent, *guests):
        for guest in guests:
            tent.invite(guest)


class TestALookAtALeanTo(_Words, EvenniaCommandTest):
    def setUp(self):
        super().setUp()
        self.thing = self.lean_to()

    def test_nobody(self):
        seen = self.seen(self.thing)
        self.assertIn(LeanTo.DESCS[LeanTo.SOUND], seen)
        self.assertIn("There is room for two under it.", seen)

    def test_oneself(self):
        shelter.over(self.char1)
        self.assertIn("You are under it. There is room for one more.", self.seen(self.thing))

    def test_another(self):
        woman = self.person("a tall woman")
        shelter.over(woman)
        self.assertIn("A tall woman is under it. There is room for one more.",
                      self.seen(self.thing))
        self.assertIn("You are under it. There is room for one more.",
                      self.seen(self.thing, woman))

    def test_two_and_oneself_first(self):
        woman = self.person("a tall woman")
        third = self.person("a stooped man")
        shelter.over(woman)
        shelter.over(self.char1)
        self.assertIn("You and a tall woman are under it. There is no room for more.",
                      self.seen(self.thing))
        self.char1.sdesc.add("a broad man")
        self.assertIn("A tall woman and a broad man are under it. There is no room for more.",
                      self.seen(self.thing, third))

    def test_by_the_readers_own_name(self):
        woman = self.person("a tall woman")
        third = self.person("a stooped man")
        self.char1.recog.add(woman, "Edda")
        shelter.over(woman)
        self.assertIn("Edda is under it.", self.seen(self.thing))
        self.assertIn("A tall woman is under it.", self.seen(self.thing, third))
        self.assertNotIn(woman.key, self.seen(self.thing, third))

    def test_a_statue_is_not_named(self):
        woman = self.person("a tall woman")
        shelter.over(woman)
        with mock.patch.object(woman.sessions, "count", return_value=0):
            self.assertTrue(woman.is_statue)                    # receipt
            seen = self.seen(self.thing)
        self.assertNotIn("tall woman", seen)
        self.assertIn("There is room for two under it.", seen)

    def test_in_clear_weather_the_places_are_as_they_were(self):
        shelter.over(self.char1)
        self.script.set_weather("clear")
        self.assertIn("You are under it. There is room for one more.", self.seen(self.thing))

    def test_a_look_gives_no_place(self):
        for _ in range(3):
            self.seen(self.thing)
        self.assertEqual(self.thing.under(), [])
        self.assertIsNone(self.thing.ndb.under)

    def test_a_look_takes_no_place_from_one_who_comes_back(self):
        shelter.over(self.char1)
        woman = self.person("a tall woman")
        self.char1.location = self.room2
        self.assertIn("There is room for two under it.", self.seen(self.thing, woman))
        self.char1.location = self.field
        self.assertEqual(self.thing.under(), [self.char1])

    def test_one_past_its_life_has_no_places(self):
        self.pass_hours(shelter.LEAN_TO_HOURS)
        self.assertFalse(self.thing.stands)                     # receipt
        seen = self.seen(self.thing)
        self.assertIn(LeanTo.DESCS[LeanTo.FAILING], seen)
        self.assertNotIn("room for", seen)


class TestALookAtATent(_Words, EvenniaCommandTest):
    def setUp(self):
        super().setUp()
        self.woman = self.person("a tall woman")

    def test_the_place_that_is_kept_for_oneself(self):
        thing = self.tent(by=self.char1)
        self.assertIn("You pitched it, and say who may shelter in it. "
                      "There is room for three in it, and one place is kept for you.",
                      self.seen(thing))
        shelter.over(self.char1)
        self.assertIn("You are in it. There is room for three more.", self.seen(thing))

    def test_one_who_is_not_invited(self):
        thing = self.tent(by=self.woman)
        self.assertIn("A tall woman pitched it, and you are not invited. There is room for "
                      "three in it, and one place is kept for a tall woman.", self.seen(thing))

    def test_a_guest(self):
        thing = self.tent(by=self.woman)
        self.let_in(thing, self.char1)
        self.assertIn("A tall woman pitched it, and has invited you.", self.seen(thing))
        shelter.over(self.char1)
        self.assertIn("You are in it. There is room for two more, and one place is kept for "
                      "a tall woman.", self.seen(thing))

    def test_the_last_place_is_the_pitchers(self):
        thing = self.tent(by=self.woman)
        guests = [self.char1, self.person("a stooped man"), self.person("a pale girl")]
        self.let_in(thing, *guests)
        for guest in guests:
            shelter.over(guest)
        self.assertIn("You, a stooped man and a pale girl are in it. "
                      "The one place left is kept for a tall woman.", self.seen(thing))
        shelter.over(self.woman)
        self.assertIn("There is no room for more.", self.seen(thing))
        self.assertNotIn("is kept", self.seen(thing))

    def test_nobodys_tent_keeps_no_place(self):
        thing = self.tent(by=self.woman)
        self.woman.delete()
        seen = self.seen(thing)
        self.assertIn("Anyone may shelter in it, or take it down. "
                      "There is room for four in it.", seen)
        self.assertNotIn("is kept", seen)

    def test_a_packed_and_a_worn_through_one_have_no_places(self):
        self.assertNotIn("room for", self.seen(self.packed()))
        seen = self.seen(self.spent())
        self.assertIn(SPENT, seen)
        self.assertNotIn("room for", seen)


class TestTheTick(_Words, EvenniaCommandTest):
    def filled(self):
        """A lean-to with two others under it."""
        thing = self.lean_to()
        for sdesc in ("a tall woman", "a stooped man"):
            shelter.over(self.person(sdesc))
        self.assertEqual(len(thing.under()), 2)                 # receipt
        return thing

    def test_no_room_and_then_the_wet(self):
        self.filled()
        self.assertEqual(self.tick(), [FULL_LEAN_TO, DAMP])
        self.assertEqual(self.tick(), [WET])

    def test_in_snow_too(self):
        self.filled()
        self.script.set_weather("snowing")
        self.assertEqual(self.answers(), [FULL_LEAN_TO])

    def test_once_though_the_weather_clears_in_between(self):
        self.filled()
        self.assertEqual(self.answers(), [FULL_LEAN_TO])
        self.script.set_weather("clear")
        self.assertEqual(self.answers(), [])
        self.script.set_weather("raining")
        self.assertEqual(self.answers(), [])

    def test_again_after_a_walk(self):
        self.filled()
        self.assertEqual(self.answers(), [FULL_LEAN_TO])
        self.char1.move_to(self.room2, quiet=True)
        self.char1.move_to(self.field, quiet=True)
        self.assertEqual(self.answers(), [FULL_LEAN_TO])

    def test_again_after_a_login(self):
        self.filled()
        self.assertEqual(self.answers(), [FULL_LEAN_TO])
        self.char1.at_post_puppet()
        self.assertEqual(self.answers(), [FULL_LEAN_TO])

    def test_again_after_a_place(self):
        thing = self.filled()
        self.assertEqual(self.answers(), [FULL_LEAN_TO])
        first, second = thing.under()
        first.location = self.room2
        self.assertEqual(self.answers(), [])
        self.assertIn(self.char1, thing.under())                # receipt
        first.location = self.field
        thing.ndb.under = [first, second]
        self.assertEqual(self.answers(), [FULL_LEAN_TO])

    def test_with_a_place_or_no_shelter_nothing_is_said(self):
        self.assertEqual(self.answers(), [])
        self.lean_to()
        self.assertEqual(self.answers(), [])

    def test_a_tent_one_is_not_let_into(self):
        thing = self.tent(by=self.person("a tall woman"))
        self.assertEqual(self.answers(), [CLOSED])
        self.assertEqual(self.answers(), [])
        self.assertEqual(thing.under(), [])

    def test_a_full_tent_to_a_guest(self):
        thing = self.tent(by=self.person("a tall woman"))
        guests = [self.person(f"a {word} man") for word in ("stooped", "broad", "pale")]
        self.let_in(thing, *guests)
        for guest in guests:
            shelter.over(guest)
        self.assertEqual(self.answers(), [CLOSED])
        self.let_in(thing, self.char1)
        self.assertEqual(self.answers(), [FULL_TENT])           # another answer

    def test_a_full_tent_that_is_nobodys(self):
        woman = self.person("a tall woman")
        self.tent(by=woman)
        woman.delete()
        for word in ("stooped", "broad", "pale", "bent"):
            shelter.over(self.person(f"a {word} man"))
        self.assertEqual(self.answers(), [FULL_TENT])

    def test_the_full_one_before_the_closed_one(self):
        self.tent(by=self.person("a pale girl"))
        self.filled()
        self.assertEqual(self.answers(), [FULL_LEAN_TO])

    def test_a_worn_through_tent_is_no_answer(self):
        self.spent(by=self.person("a tall woman"))
        self.assertEqual(self.answers(), [])

    def test_only_the_one_it_is_true_of_is_told(self):
        self.filled()
        third = self.person("a pale girl")
        self.assertEqual([line for line in self.tick(third) if line in ANSWERS], [])


class TestTheHelp(EvenniaCommandTest):
    def topic(self, name):
        return self.call(CmdHelp(), name, cmdset=CharacterCmdSet())

    def test_each_name_answers(self):
        for name in ("shelter", "tent", "lean-to", "camp"):
            with self.subTest(topic=name):
                self.assertIn("first come, first served", self.topic(name))

    def test_the_commands_keep_theirs(self):
        for name in ("pitch tent", "build lean-to", "take down tent", "invite"):
            with self.subTest(topic=name):
                self.assertIn("Usage:", self.topic(name))

    def test_warmth_names_it(self):
        from world import warmth_help

        text = warmth_help.help_text()
        self.assertIn("A lean-to or a tent keeps rain and snow off", text)
        self.assertIn("|whelp shelter|n", text)


class TestTheHelpsText(EvenniaTest):
    def text(self):
        from world import shelter_help

        return shelter_help.help_text()

    def test_the_places_and_no_other_number(self):
        text = self.text()
        self.assertIn("keeps rain and snow off two", text)
        self.assertIn("off four", text)
        self.assertIsNone(re.search(r"\d", text), text)
        for word in ("six", "hour", "minute", "%"):
            self.assertNotIn(word, text)

    def test_the_places_follow_the_classes(self):
        with mock.patch.object(LeanTo, "PLACES", 5), mock.patch.object(Tent, "PLACES", 9):
            text = self.text()
        self.assertIn("off five", text)
        self.assertIn("off nine", text)

    def test_it_promises_no_warmth(self):
        self.assertIn("Neither warms you.", self.text())

    def test_it_says_when_a_place_is_taken(self):
        self.assertIn("once the rain or the snow reaches you", self.text())


class TestTheLeftovers(_Words, EvenniaCommandTest):
    def test_repair_at_a_pitched_tent(self):
        thing = self.tent(by=self.char1)
        for name in ("tent", "pitched tent"):
            self.assertEqual(self.type(f"repair {name}"), [IS_PITCHED])
        thing.condition = 0
        self.assertEqual(self.type("repair tent"), [IS_PITCHED])

    def test_the_one_in_hand_before_the_pitched_one(self):
        self.tent(by=self.char1)
        self.packed()
        self.assertEqual(self.type("repair tent"), ["Your tent is already in good repair."])

    def test_what_is_nowhere_and_a_loose_one(self):
        self.tent()
        for name in ("tent", "anvil"):
            self.assertEqual(self.type(f"repair {name}"), [f"Could not find '{name}'."])

    def test_the_help_of_repair(self):
        text = " ".join(CmdRepair.__doc__.split())
        self.assertIn("repair <item>", text)
        for word in ("garment", "tool", "tent", "must be taken down first"):
            self.assertIn(word, text)
        self.assertNotIn("<garment>", text)

    def test_the_description_is_true_of_a_packed_one(self):
        seen = self.seen(self.packed())
        self.assertIn("Four panels of heavy cloth, with wooden poles and doubled twine guys to "
                      "hold them taut.", seen)
        self.assertNotIn("held taut", seen)

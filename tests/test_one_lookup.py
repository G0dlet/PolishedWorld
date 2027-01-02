"""
One lookup for what a word means, and the two faults (Hearth Magic MH-T4;
MHD4, MHD5, MHD8).

  * The matcher: a whole name goes before the start of one, the start before a
    part, and more than one fit is no fit.
  * The lookup answers for one body, over every kind of knowledge there is.
    Only recipes are in it today, so a second kind is made here and patched in
    beside them: that one can be is what the lookup is built for (MH-T5).
  * `learn` asks the thing what it teaches. Only a scroll and a book answer,
    so a crafted garment or tool, which carries its recipe's name for
    `disassemble`, is neither learned from nor used up.
  * A lesson is given by a teacher who is awake. One who sleeps, has collapsed
    or lies senseless gives none, and the offer stands: who wakes within its
    time can still teach.

The lines are typed here and not imported, so that a change to a word has to
change this file too. The sleep, the collapse and the wound are the game's own
and no patched answer of `is_helpless`.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_one_lookup
"""

import time
from unittest import mock

from evennia.objects.models import ObjectDB
from evennia.prototypes.spawner import spawn
from evennia.utils.ansi import strip_ansi
from evennia.utils.test_resources import EvenniaCommandTest, EvenniaTest, EvenniaTestCase

from commands.crafting_commands import (
    CmdDisassemble,
    CmdInscribe,
    CmdLearn,
    CmdScribe,
    CmdTeach,
    _resolve_recipe,
)
from tests.names_fixture import shown
from tests.test_activity_log import ActivityLogMixin
from tests.test_names_teach_arrival import _Lesson
from typeclasses.objects import Object
from world import knowledge, sleep, wounds
from world.recipe_mastery import MASTERY_TRANSMIT_THRESHOLD

CHARACTER = "typeclasses.characters.Character"
CLOTH, SHIRT, CUIRASS = "cloth", "linen shirt", "linen cuirass"
LEATHER, TWINE = "leather", "twine"     # twine is known to everyone

NOTHING_WRITTEN = "There's nothing written there to learn from."
NOTHING_LEFT = "There's nothing to learn from that."
NO_STATE = "A weathered woman is in no state to teach."
LAPSED = "That lesson has lapsed."
NO_SUCH = "You don't know of any recipe by that name."


class TestMatchName(EvenniaTestCase):
    """The matcher alone, on names of its own."""

    NAMES = ("ash", "ashen cloak", "ashen hood", "wash tub", "bow")

    def match(self, word):
        return knowledge.match_name(word, self.NAMES)

    def test_a_whole_name_goes_before_a_shortened_one(self):
        self.assertEqual(self.match("ash"), "ash")

    def test_the_start_of_a_name(self):
        self.assertEqual(self.match("ashen c"), "ashen cloak")

    def test_the_start_goes_before_a_part(self):
        # "wa" begins one name; "w" begins one and is a part of another.
        self.assertEqual(self.match("w"), "wash tub")

    def test_a_part_of_a_name(self):
        self.assertEqual(self.match("tub"), "wash tub")

    def test_more_than_one_start_is_no_fit(self):
        self.assertIsNone(self.match("ashen"))

    def test_more_than_one_part_is_no_fit(self):
        self.assertIsNone(self.match("en "))

    def test_no_fit_and_no_word(self):
        self.assertIsNone(self.match("silk"))
        self.assertIsNone(self.match(""))


class TestLookUp(EvenniaTest):
    """The lookup as it is: recipes alone."""

    character_typeclass = CHARACTER

    def test_a_word_finds_a_recipe(self):
        for word, name in (("leather", LEATHER), ("hand", "hand line"),
                           ("linen s", SHIRT), ("cuirass", CUIRASS)):
            with self.subTest(word=word):
                found = knowledge.look_up(self.char1, word)
                self.assertEqual((found.kind, found.name), ("recipe", name))

    def test_a_word_that_finds_none(self):
        for word in ("linen", "moonsilk", "ignite", ""):
            with self.subTest(word=word):
                self.assertIsNone(knowledge.look_up(self.char1, word))

    def test_a_written_name_is_taken_whole(self):
        self.assertEqual(knowledge.look_up_exact(SHIRT).name, SHIRT)
        for name in ("linen s", "moonsilk", "", None):
            with self.subTest(name=name):
                self.assertIsNone(knowledge.look_up_exact(name))

    def test_what_everyone_knows(self):
        self.assertTrue(knowledge.look_up_exact(TWINE).is_common())
        self.assertFalse(knowledge.look_up_exact(CLOTH).is_common())

    def test_known_and_learned_and_passed_on(self):
        cloth = knowledge.look_up_exact(CLOTH)
        self.assertFalse(cloth.known_by(self.char1))
        cloth.teach(self.char1)
        self.assertTrue(cloth.known_by(self.char1))
        self.assertTrue(self.char1.knows_recipe(CLOTH))
        self.assertFalse(cloth.known_by(self.char2))

        self.char1.recipe_mastery.add(CLOTH, MASTERY_TRANSMIT_THRESHOLD - 1)
        self.assertFalse(cloth.may_be_passed_on_by(self.char1))
        self.char1.recipe_mastery.add(CLOTH, 1)
        self.assertTrue(cloth.may_be_passed_on_by(self.char1))


class _Song:
    """A second kind, as MH-T5 will add one: who knows none hears of none."""

    kind = "song"
    SONGS = ("linen", "cloth weaver's song", "moonrise")
    singers = ()

    def __init__(self, name):
        self.name = name

    @classmethod
    def names_for(cls, char):
        return cls.SONGS if char in cls.singers else ()

    @classmethod
    def exists(cls, name):
        return name in cls.SONGS


class TestASecondKind(EvenniaTest):
    """A second row answers beside the first, by the same rule (MHD5)."""

    character_typeclass = CHARACTER

    def setUp(self):
        super().setUp()
        for patcher in (mock.patch.object(knowledge, "KINDS", (*knowledge.KINDS, _Song)),
                        mock.patch.object(_Song, "singers", (self.char1,))):
            patcher.start()
            self.addCleanup(patcher.stop)

    def found(self, word, char=None):
        found = knowledge.look_up(char or self.char1, word)
        return found and (found.kind, found.name)

    def test_a_whole_name_in_one_goes_before_a_start_in_the_other(self):
        self.assertEqual(self.found("linen"), ("song", "linen"))
        self.assertEqual(self.found("cloth"), ("recipe", CLOTH))

    def test_a_shortened_name_that_fits_both_kinds_fits_none(self):
        self.assertEqual(self.found("clot", self.char2), ("recipe", CLOTH))
        self.assertIsNone(self.found("clot"))

    def test_who_may_not_hear_of_it_is_told_nothing(self):
        self.assertEqual(self.found("moonrise"), ("song", "moonrise"))
        self.assertIsNone(self.found("moonrise", self.char2))

    def test_a_written_name_finds_its_kind(self):
        self.assertEqual(knowledge.look_up_exact("moonrise").kind, "song")
        self.assertEqual(knowledge.look_up_exact(CLOTH).kind, "recipe")

    def test_what_is_crafted_is_never_of_another_kind(self):
        self.assertIsNone(_resolve_recipe("moonrise"))
        self.assertIsNone(_resolve_recipe("linen"))


class TestResolveRecipe(EvenniaTestCase):
    """`craft` and `recipes` still find what they found."""

    def test_by_the_same_rule(self):
        for word, name in (("leather", LEATHER), ("hand", "hand line"),
                           ("cuirass", CUIRASS)):
            with self.subTest(word=word):
                self.assertEqual(_resolve_recipe(word).name, name)
        for word in ("linen", "moonsilk", ""):
            with self.subTest(word=word):
                self.assertIsNone(_resolve_recipe(word))


class TestTheCommandsNames(EvenniaCommandTest):
    """A shortened name and an ambiguous one, at the commands that take one."""

    character_typeclass = CHARACTER

    def setUp(self):
        super().setUp()
        for name in (SHIRT, CUIRASS):
            self.char1.learn_recipe(name)
            self.char1.recipe_mastery.add(name, MASTERY_TRANSMIT_THRESHOLD)
        self.char1.skills.get("craft").current = 60

    def hand(self, *keys):
        for thing in spawn(*keys):
            thing.move_to(self.char1, quiet=True)

    def test_inscribe(self):
        self.hand("cloth")
        self.call(CmdInscribe(), "linen", NO_SUCH, caller=self.char1)
        self.call(CmdInscribe(), "linen s",
                  "You carefully inscribe the linen shirt recipe", caller=self.char1)

    def test_scribe(self):
        self.hand("cloth", "cloth", "twine")
        self.call(CmdScribe(), "linen", "You don't know of any recipe called 'linen'.",
                  caller=self.char1)
        self.call(CmdScribe(), "linen s, cuirass",
                  "You bind a book of linen shirt, linen cuirass.", caller=self.char1)

    def test_teach(self):
        self.call(CmdTeach(), "linen to Char2", NO_SUCH, caller=self.char1)
        with mock.patch.object(type(self.char2), "has_account",
                               new_callable=mock.PropertyMock, return_value=1):
            self.call(CmdTeach(), f"linen s to {self.char2.key}", "You offer to teach",
                      caller=self.char1)
        self.assertEqual(self.char2.ndb.pending_teach[:2], (self.char1, SHIRT))


class TestOnlyWhatIsWrittenTeaches(ActivityLogMixin, EvenniaCommandTest):
    """`learn` on what a craft made, and on what never could teach."""

    character_typeclass = CHARACTER

    def crafted(self, prototype, recipe):
        """A thing as a player's craft leaves it: the prototype and the stamp."""
        (thing,) = spawn(prototype)
        thing.db.recipe = recipe
        thing.location = self.char1
        return thing

    def assert_teaches_nothing(self, thing, recipe, typed=None):
        pk = thing.pk
        told = self.call(CmdLearn(), typed or thing.key, caller=self.char1)
        self.assertEqual(told, NOTHING_WRITTEN)
        self.assertFalse(self.char1.knows_recipe(recipe))
        self.assertTrue(ObjectDB.objects.filter(id=pk).exists())
        self.assertEqual(thing.location, self.char1)
        self.assertEqual(self.activity_records("knowledge"), [])

    def test_a_crafted_shirt(self):
        shirt = self.crafted("linen_shirt", SHIRT)
        self.assert_teaches_nothing(shirt, SHIRT)
        self.assertEqual(shirt.db.recipe, SHIRT)    # `disassemble` still has it

    def test_by_either_form(self):
        shirt = self.crafted("linen_shirt", SHIRT)
        self.assert_teaches_nothing(shirt, SHIRT, "from linen shirt")
        self.assert_teaches_nothing(shirt, SHIRT, "linen shirt from linen shirt")

    def test_a_worn_one(self):
        shirt = self.crafted("linen_shirt", SHIRT)
        self.assertTrue(shirt.wear(self.char1, True, quiet=True))
        self.assert_teaches_nothing(shirt, SHIRT)
        self.assertTrue(shirt.db.worn)

    def test_a_tool(self):
        self.assert_teaches_nothing(self.crafted("healers_kit", "healer's kit"), "healer's kit")

    def test_what_no_one_made(self):
        self.assert_teaches_nothing(self.crafted("stone", None), "stone")

    def test_a_shirt_is_still_taken_apart(self):
        self.crafted("linen_shirt", SHIRT)
        with mock.patch("world.skillcheck.randint", return_value=1):
            self.call(CmdDisassemble(), SHIRT, caller=self.char1)
        self.assertTrue(self.char1.knows_recipe(SHIRT))

    def test_only_a_scroll_and_a_book_answer(self):
        self.assertFalse(hasattr(Object, "teaches"))
        for prototype in ("linen_shirt", "bone_needle", "stone"):
            (thing,) = spawn(prototype)
            self.assertFalse(hasattr(thing, "teaches"), prototype)


class TestScrollsAndBooks(EvenniaCommandTest):
    """What is written on, and one from before this change."""

    character_typeclass = CHARACTER

    def hand(self, prototype, **stored):
        (thing,) = spawn(prototype)
        for name, value in stored.items():
            thing.attributes.add(name, value)
        thing.location = self.char1
        return thing

    def test_what_they_answer(self):
        self.assertEqual(self.hand("scroll", recipe=CLOTH).teaches(), [CLOTH])
        self.assertEqual(self.hand("scroll").teaches(), [])
        self.assertEqual(self.hand("book", recipes=[CLOTH, SHIRT]).teaches(), [CLOTH, SHIRT])
        self.assertEqual(self.hand("book").teaches(), [])

    def test_a_scroll_from_before(self):
        # The Attribute alone, as the older code left it.
        scroll = self.hand("scroll", recipe=CLOTH)
        self.call(CmdLearn(), "scroll",
                  "You study the recipe scroll and commit the cloth recipe to memory. "
                  "Its work done, the scroll crumbles away.", caller=self.char1)
        self.assertTrue(self.char1.knows_recipe(CLOTH))
        self.assertIsNone(scroll.pk)

    def test_a_book_from_before(self):
        book = self.hand("book", recipes=[CLOTH, SHIRT], condition=80)
        self.call(CmdLearn(), "linen shirt from book",
                  "You study the linen shirt recipe from the recipe book",
                  caller=self.char1)
        self.assertTrue(self.char1.knows_recipe(SHIRT))
        self.assertFalse(self.char1.knows_recipe(CLOTH))
        self.assertEqual(book.condition, 60)

    def test_a_book_asks_which(self):
        book = self.hand("book", recipes=[CLOTH], condition=80)
        told = self.call(CmdLearn(), "book", caller=self.char1)
        self.assertEqual(
            told, "Which recipe? (usage: learn <recipe> from <book>). That book holds: cloth.")
        self.call(CmdLearn(), "twine from book",
                  "That book doesn't hold a twine recipe. It holds: cloth.",
                  caller=self.char1)
        self.assertEqual(book.condition, 80)

    def test_a_blank_one(self):
        for prototype in ("scroll", "book"):
            with self.subTest(prototype):
                blank = self.hand(prototype)
                self.call(CmdLearn(), prototype, NOTHING_LEFT, caller=self.char1)
                self.assertIsNotNone(blank.pk)

    def test_what_is_written_and_cannot_be_learned(self):
        # A recipe since removed, and one that everyone knows: nothing is spent.
        common = "Everyone already knows this. There's nothing to learn."
        for name, line in (("moonsilk", NOTHING_LEFT), (TWINE, common)):
            with self.subTest(name):
                scroll = self.hand("scroll", recipe=name)
                book = self.hand("book", recipes=[name], condition=80)
                self.call(CmdLearn(), "scroll", line, caller=self.char1)
                self.call(CmdLearn(), f"{name} from book", line, caller=self.char1)
                self.assertIsNotNone(scroll.pk)
                self.assertEqual(book.condition, 80)
                self.assertFalse(self.char1.knows_recipe(name))
                scroll.delete()
                book.delete()

    def test_what_one_knows_already(self):
        self.char1.learn_recipe(CLOTH)
        book = self.hand("book", recipes=[CLOTH], condition=80)
        self.call(CmdLearn(), "cloth from book",
                  "You already know this recipe. You leaf past it, leaving the book untouched.",
                  caller=self.char1)
        self.assertEqual(book.condition, 80)


class TestOnlyAWakingTeacherTeaches(ActivityLogMixin, _Lesson):
    """char1 has offered cloth to char2, and something has happened to char1."""

    def setUp(self):
        super().setUp()
        for target in ("world.sleep.delay", "world.wounds.delay"):
            patcher = mock.patch(target)
            patcher.start()
            self.addCleanup(patcher.stop)
        self.offer()

    def learn(self, typed=f"{CLOTH} from weathered"):
        return strip_ansi(self.call(CmdLearn(), typed, caller=self.char2))

    def asleep(self):
        self.char1.traits.fatigue.current = 40
        sleep.lie_down(self.char1)
        self.assertTrue(sleep.is_asleep(self.char1))        # premise

    def assert_no_lesson(self, typed=f"{CLOTH} from weathered"):
        self.char1.msg.reset_mock()
        self.assertEqual(self.learn(typed), NO_STATE)
        self.assertFalse(self.char2.knows_recipe(CLOTH))
        self.assertEqual(self.char2.ndb.pending_teach[:2], (self.char1, CLOTH))
        self.char1.msg.assert_not_called()
        self.assertEqual(self.activity_records("knowledge"), [])

    def test_awake(self):
        self.assertIn("walks you through the cloth recipe", self.learn())
        self.assertTrue(self.char2.knows_recipe(CLOTH))

    def test_asleep(self):
        self.asleep()
        self.assert_no_lesson()
        self.assert_no_lesson("from weathered")
        self.assertTrue(sleep.is_asleep(self.char1))        # and is not woken

    def test_collapsed(self):
        self.char1.traits.fatigue.current = 0
        self.char1.collapse()
        self.assertTrue(self.char1.db.collapsed)            # premise
        self.assert_no_lesson()

    def test_senseless(self):
        wounds.knock_out(self.char1, "head", 10)
        self.assertTrue(wounds.lies_senseless(self.char1))  # premise
        self.assert_no_lesson()

    def test_awake_again_within_the_offers_time(self):
        self.asleep()
        self.assert_no_lesson()
        sleep.get_up(self.char1)
        self.assertIn("walks you through the cloth recipe", self.learn())
        self.assertTrue(self.char2.knows_recipe(CLOTH))
        self.assertIsNone(self.char2.ndb.pending_teach)

    def test_an_offer_whose_time_is_out_has_lapsed_all_the_same(self):
        self.asleep()
        self.char2.ndb.pending_teach = (self.char1, CLOTH, time.time() - 1)
        self.assertEqual(self.learn(), LAPSED)
        self.assertIsNone(self.char2.ndb.pending_teach)

    def test_a_sleeper_in_another_room_has_gone(self):
        self.asleep()
        self.char1.location = self.room2
        self.assertEqual(self.learn(), LAPSED)

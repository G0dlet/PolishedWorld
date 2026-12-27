"""
A look at a body is one text (BACKLOG *What a looker reads of a dressed and
armed body*).

WHY THIS MODULE EXISTS
----------------------
Until this task each part of a look -- the clothes, the hands, the cold, the
fight, the ground -- was a line of its own that began with the body's name, so
a looker could read the name six times. Now the title row says who it is, and
the text says *She is*, *They are* or, to the body itself, *You are*.

WHAT EACH TEST PUTS PRESSURE ON
-------------------------------
    TestTheText     the whole look, word for word, for a stranger, one who
                    knows her and herself; the order; a target reads *you*
    TestTheParts    what joins the clothes and the hands; no clothes; a
                    garment under another; a wear style; the pronouns
    TestTheList     the owner's list: without what is held or worn, no line
                    when it is empty, and nobody else's
    TestTheArticle  the names that take no article, against every prototype

The modules of the single parts keep their own pressure: test_gear_display
(the hands), test_comfort_seen (the cold), test_fight_look (the fight) and
test_fight_prone (the ground). The texts are typed here by hand.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_look_one_text
"""

from unittest import mock

from evennia.prototypes.spawner import spawn
from evennia.utils.ansi import strip_ansi
from evennia.utils.create import create_object
from evennia.utils.utils import all_from_module

from tests.names_fixture import describe
from tests.test_fight_beat import _Beat
from tests.test_fight_exchange import CHARACTER
from tests.test_fight_leave import _accounts
from world import fight, gear, room_text

WORN = "world.thermal.worn_warmth"
CLOTHES = "a wool tunic, a fur cloak and leather boots"
HANDS = "a stone knife in the right hand and a club in the left hand"

# Prototype keys that end in *s* and are one thing all the same.
ONE_THING = {"handful of berries", "linen cuirass", "sea bass"}


class _Body(_Beat):
    """char1 is looked at: a woman to char2, *Mia* to char3."""

    def setUp(self):
        super().setUp()
        accounts = _accounts(self.char1)
        accounts.start()
        self.addCleanup(accounts.stop)
        self.char3 = create_object(CHARACTER, key="Char3", location=self.room1,
                                   home=self.room1)
        self.addCleanup(lambda: self.char3.pk and self.char3.delete())
        describe(self.char1, self.char2, self.char3)
        self.char3.recog.add(self.char1, "Mia")
        self.sex("female")
        self.room1.db.thermal_regime = "temperate"
        for obj in self.char1.contents:
            obj.delete()

    def sex(self, sex):
        """The facts' sex alone; the short description stays the fixture's."""
        patcher = mock.patch.object(type(self.char1), "gender", sex)
        patcher.start()
        self.addCleanup(patcher.stop)

    def give(self, key, worn=None):
        obj = spawn(key)[0]
        self.addCleanup(lambda: obj.pk and obj.delete())
        obj.location = self.char1
        if worn:
            obj.db.worn = worn
        return obj

    def dress(self):
        for key in ("wool_tunic", "fur_cloak", "leather_boots"):
            self.give(key, worn=True)

    def arm(self):
        for key in ("stone_knife", "club"):
            gear.hold(self.char1, self.give(key))

    def look(self, looker, body=None):
        text = strip_ansi((body or self.char1).return_appearance(looker))
        return text.replace(f"({self.char1.dbref})", "").splitlines()


class TestTheText(_Body):
    def everything(self, looker):
        """The look with every part to say, and a club to spare."""
        self.dress()
        self.arm()
        self.give("club")
        self.char1.db.desc = "Ash is ground into the lines of her hands."
        self.room1.db.thermal_regime = "cold"
        self.begin()
        with mock.patch(WORN, return_value=0), \
                mock.patch.object(fight, "lies", return_value=True):
            return self.look(looker)

    def test_a_stranger(self):
        self.assertEqual(self.everything(self.char2), [
            "A weathered woman",
            "Ash is ground into the lines of her hands.",
            f"She is wearing {CLOTHES}, and holding {HANDS}. "
            "She is shivering, blue about the lips. "
            "She is attacking the rabbit. She is lying on the ground.",
        ])

    def test_one_who_knows_her(self):
        self.assertEqual(self.everything(self.char3), [
            "Mia",
            "Ash is ground into the lines of her hands.",
            f"She is wearing {CLOTHES}, and holding {HANDS}. "
            "She is shivering, blue about the lips. "
            "She is attacking the rabbit. She is lying on the ground.",
        ])

    def test_herself(self):
        self.assertEqual(self.everything(self.char1), [
            "Char",
            "Ash is ground into the lines of her hands.",
            f"You are wearing {CLOTHES}, and holding {HANDS}. "
            "You are shivering, blue about the lips. "
            "You are attacking the rabbit. You are lying on the ground.",
            "You are carrying a club.",
        ])

    def test_the_one_attacked(self):
        self.begin(self.char2)
        self.assertEqual(self.look(self.char2), [
            "A weathered woman", "She is wearing nothing. She is attacking you."])

    def test_a_name_in_lower_case_takes_the_capital_in_the_title(self):
        self.char1.key = "tester"
        self.char3.recog.add(self.char1, "mia of the Ford")
        self.assertEqual(self.look(self.char1)[0], "Tester")
        self.assertEqual(self.look(self.char3)[0], "Mia of the Ford")


class TestTheParts(_Body):
    def text(self, looker=None):
        return self.look(looker or self.char2)[1:]

    def test_nothing_worn_is_said(self):
        self.assertEqual(self.text(), ["She is wearing nothing."])

    def test_nothing_worn_and_something_held(self):
        gear.hold(self.char1, self.give("quarterstaff"))
        self.assertEqual(self.text(), [
            "She is wearing nothing and holding a quarterstaff in both hands."])

    def test_one_garment_and_something_held(self):
        self.give("wool_tunic", worn=True)
        gear.hold(self.char1, self.give("club"))
        self.assertEqual(self.text(), [
            "She is wearing a wool tunic and holding a club in the right hand."])

    def test_a_garment_under_another_is_not_named(self):
        tunic = self.give("wool_tunic", worn=True)
        shirt = self.give("linen_shirt", worn=True)
        shirt.db.covered_by = tunic
        self.assertEqual(self.text(), ["She is wearing a wool tunic."])

    def test_a_wear_style_follows_the_garment(self):
        self.give("fur_cloak", worn="loosely over one shoulder")
        self.assertEqual(self.text(), [
            "She is wearing a fur cloak loosely over one shoulder."])

    def test_the_pronouns(self):
        for sex, says in (("male", "He is"), ("plural", "They are")):
            with self.subTest(sex=sex):
                self.sex(sex)
                self.assertEqual(self.text(), [f"{says} wearing nothing."])
                self.assertEqual(self.text(self.char1), ["You are wearing nothing."])


class TestTheList(_Body):
    def test_without_what_is_held_or_worn(self):
        self.dress()
        self.arm()
        for key in ("club", "club", "shoes"):
            self.give(key)
        self.assertEqual(self.look(self.char1)[-1],
                         "You are carrying two clubs and shoes.")

    def test_no_line_when_all_of_it_is_held(self):
        self.arm()
        self.assertEqual(self.look(self.char1), [
            "Char", f"You are wearing nothing and holding {HANDS}."])

    def test_what_a_useless_hand_held_is_in_the_list(self):
        gear.hold(self.char1, self.give("club"))
        self.char1.db.wound_states = {"right_arm": "maimed"}
        self.assertEqual(self.look(self.char1)[-1], "You are carrying a club.")

    def test_nobody_else_reads_it(self):
        self.give("club")
        self.assertNotIn("club", " ".join(self.look(self.char2)))


class TestTheArticle(_Body):
    def keys(self):
        found = {proto["key"] for proto in all_from_module("world.prototypes").values()
                 if isinstance(proto, dict) and "key" in proto}
        self.assertGreater(len(found), 80)                  # receipt
        return found

    def test_every_name_in_the_list_is_a_prototypes(self):
        self.assertEqual(room_text.NO_ARTICLE - self.keys(), set())

    def test_every_plural_key_is_in_the_list(self):
        plural = {key for key in self.keys() if key.endswith("s")}
        self.assertEqual(plural - room_text.NO_ARTICLE, ONE_THING)

    def test_what_is_no_one_thing_takes_none(self):
        for key, reads in (
            ("soft_leather_trews", "soft leather trews"), ("bone_armour", "bone armour"),
            ("deer_meat", "raw venison"), ("linen_cuirass", "a linen cuirass"),
        ):
            with self.subTest(key=key):
                self.assertEqual(room_text.with_article(self.give(key), self.char2), reads)

    def test_the_other_lists_keep_theirs(self):
        self.assertEqual(
            room_text.numbered_names([self.give("shoes")], self.char1), ["a shoes"])

"""
Tests for what a launcher takes and what an item of ammunition is
(Projectiles decomposition PJ-T3; locks PJ7 (4), PJ8, PJ9 (2), PJD8,
PJD13 (1)): the kinds, the ammunition's table, its three readers, and the
two words a launcher's row gives the fight.

PJ-T3's STOPP 0 (Adam, 2026-12-09): `verb` and `noun` are fields of every
weapon row, None outside the launchers, and `melee._words` reads them with
`or`; `AMMUNITION_KINDS` names every kind with its word, so a launcher's row
that names an undeclared kind fails here and not as a bow that never takes
anything; `AMMUNITION` is keyed by prototype, as `WEAPONS` is (GR16);
`carried_of_kind` reads `body.contents` one level down, so what is in a
sack or a backpack the body carries is not found (PJ7 (4)); an undeclared
kind is the caller's mistake and raises `ValueError`.

The test row's *in the pack* is the body's own inventory: `pack` is also
the backpack's alias (world/prototypes.py), and a backpack is a container,
read here beside the sack.

Every expected value is typed here by hand, not read from the module.
"""

from types import MappingProxyType
from unittest import TestCase

from evennia.prototypes.spawner import spawn
from evennia.utils import create
from evennia.utils.test_resources import EvenniaTest

from world import gear, melee

CHARACTER = "typeclasses.characters.Character"

BITE = {"skill": "bite", "damage": "1D6", "size": "S"}


class TestTheKinds(TestCase):
    """
    Pressures PJD8 (1) and (3): a launcher that names no kind or the wrong
    one, a kind named and never declared (a typo that would leave a launcher
    taking nothing in silence), and the bow's kind given a row (PJM10).
    """

    def test_the_kinds_and_their_words(self):
        self.assertEqual(
            dict(gear.AMMUNITION_KINDS), {"bullet": "bullets", "arrow": "arrows"})

    def test_the_two_launchers_and_no_other(self):
        self.assertEqual(
            {key: row["ammunition"] for key, row in gear.WEAPONS.items()
             if row["ammunition"] is not None},
            {"sling": "bullet", "bow": "arrow"},
        )

    def test_every_kind_named_is_declared(self):
        for key, row in gear.WEAPONS.items():
            if row["ammunition"] is not None:
                with self.subTest(weapon=key):
                    self.assertIn(row["ammunition"], gear.AMMUNITION_KINDS)
        for key, row in gear.AMMUNITION.items():
            with self.subTest(ammunition=key):
                self.assertIn(row["kind"], gear.AMMUNITION_KINDS)

    def test_a_natural_weapon_takes_nothing(self):
        self.assertIsNone(gear.natural_weapon("bite", BITE)["ammunition"])

    def test_the_sling_bullet_is_a_bullet_and_spent(self):
        self.assertEqual(
            dict(gear.AMMUNITION), {"sling_bullet": {"kind": "bullet", "spent": True}})

    def test_the_slings_kind_has_a_row_and_the_bows_none(self):
        self.assertTrue(gear.any_of_kind("bullet"))
        self.assertFalse(gear.any_of_kind("arrow"))

    def test_an_undeclared_kind_raises(self):
        with self.assertRaises(ValueError):
            gear.any_of_kind("bulet")


class TestNothingIsWritable(TestCase):
    """
    Pressures PJM13: the ammunition's row handed out shared, as a weapon
    row is, so one caller's write would make every bullet unspent.
    """

    def test_a_row_refuses_a_write(self):
        with self.assertRaises(TypeError):
            gear.AMMUNITION["sling_bullet"]["spent"] = False
        self.assertIs(gear.AMMUNITION["sling_bullet"]["spent"], True)

    def test_the_tables_refuse_a_new_row(self):
        with self.assertRaises(TypeError):
            gear.AMMUNITION["arrow"] = gear.AMMUNITION["sling_bullet"]
        with self.assertRaises(TypeError):
            gear.AMMUNITION_KINDS["stone"] = "stones"

    def test_the_tables_are_proxies(self):
        self.assertIsInstance(gear.AMMUNITION, MappingProxyType)
        self.assertIsInstance(gear.AMMUNITION_KINDS, MappingProxyType)
        for row in gear.AMMUNITION.values():
            self.assertIsInstance(row, MappingProxyType)


class TestTheTwoWords(TestCase):
    """
    Pressures PJD13 (1): a launcher's row without its words, a close
    weapon's row given them (its blow would read *shoot*), and `_words`
    reading a None field as the word.
    """

    def test_the_launchers_shoot(self):
        for key in ("sling", "bow"):
            with self.subTest(item=key):
                self.assertEqual(melee._words(gear.WEAPONS[key]), ("shoot", "shot"))

    def test_every_other_row_strikes(self):
        for key, row in gear.WEAPONS.items():
            if key in ("sling", "bow"):
                continue
            with self.subTest(item=key):
                self.assertEqual((row["verb"], row["noun"]), (None, None))
                self.assertEqual(melee._words(row), ("strike", "blow"))

    def test_a_natural_weapon_keeps_its_own(self):
        self.assertEqual(melee._words(gear.natural_weapon("bite", BITE)), ("bite", "bite"))

    def test_no_weapon_strikes(self):
        self.assertEqual(melee._words(None), ("strike", "blow"))


class _Ammunition(EvenniaTest):
    character_typeclass = CHARACTER

    def _spawn(self, key, location=None):
        obj = spawn(key)[0]
        self.addCleanup(lambda: obj.pk and obj.delete())
        if location is not None:
            obj.location = location
        return obj


class TestTheItemsRow(_Ammunition):
    """
    Pressures GR16's lookup for the new table: an item read by its name and
    not its prototype tag, and an item with no row read as ammunition.
    """

    def test_a_spawned_bullet_reads_its_row(self):
        bullet = self._spawn("sling_bullet")
        self.assertIs(gear.ammunition(bullet), gear.AMMUNITION["sling_bullet"])
        self.assertIsNone(gear.weapon(bullet))

    def test_a_weapon_is_no_ammunition(self):
        self.assertIsNone(gear.ammunition(self._spawn("sling")))

    def test_the_name_is_not_the_key(self):
        fake = create.create_object("typeclasses.objects.Object", key="sling bullet")
        self.addCleanup(fake.delete)
        self.assertIsNone(gear.ammunition(fake))

    def test_an_object_with_no_tag_is_none(self):
        self.assertIsNone(gear.ammunition(self.obj1))


class TestWhatABodyCarries(_Ammunition):
    """
    Pressures PJ7 (4): a bullet in a sack or a backpack the body carries
    counted (PJM11), the kind compared with the prototype's key and not the
    row's kind (PJM12, which finds nothing at all), a bullet on the floor
    counted, and a deleted bullet still read.
    """

    def test_in_the_hand(self):
        bullet = self._spawn("sling_bullet", self.char1)
        gear.hold(self.char1, bullet)
        self.assertEqual(gear.carried_of_kind(self.char1, "bullet"), (bullet,))

    def test_loose_in_the_inventory(self):
        bullets = [self._spawn("sling_bullet", self.char1) for _ in range(3)]
        self.assertEqual(set(gear.carried_of_kind(self.char1, "bullet")), set(bullets))

    def test_not_in_a_carried_sack(self):
        sack = self._spawn("sack", self.char1)
        self._spawn("sling_bullet", sack)
        self.assertEqual(gear.carried_of_kind(self.char1, "bullet"), ())

    def test_not_in_a_carried_backpack(self):
        pack = self._spawn("backpack", self.char1)
        self._spawn("sling_bullet", pack)
        self.assertEqual(gear.carried_of_kind(self.char1, "bullet"), ())

    def test_the_hand_and_the_inventory_and_not_the_sack(self):
        held = self._spawn("sling_bullet", self.char1)
        gear.hold(self.char1, held)
        loose = self._spawn("sling_bullet", self.char1)
        sack = self._spawn("sack", self.char1)
        self._spawn("sling_bullet", sack)
        self.assertEqual(set(gear.carried_of_kind(self.char1, "bullet")), {held, loose})

    def test_not_on_the_floor(self):
        self._spawn("sling_bullet", self.room1)
        self.assertEqual(gear.carried_of_kind(self.char1, "bullet"), ())

    def test_a_deleted_bullet_is_gone(self):
        kept = self._spawn("sling_bullet", self.char1)
        spent = self._spawn("sling_bullet", self.char1)
        spent.delete()
        self.assertEqual(gear.carried_of_kind(self.char1, "bullet"), (kept,))

    def test_other_things_and_other_kinds(self):
        self._spawn("sling", self.char1)
        self._spawn("club", self.char1)
        self.assertEqual(gear.carried_of_kind(self.char1, "bullet"), ())
        self._spawn("sling_bullet", self.char1)
        self.assertEqual(gear.carried_of_kind(self.char1, "arrow"), ())

    def test_the_answer_is_a_tuple(self):
        self._spawn("sling_bullet", self.char1)
        self.assertIsInstance(gear.carried_of_kind(self.char1, "bullet"), tuple)

    def test_an_undeclared_kind_raises(self):
        with self.assertRaises(ValueError):
            gear.carried_of_kind(self.char1, "sling_bullet")

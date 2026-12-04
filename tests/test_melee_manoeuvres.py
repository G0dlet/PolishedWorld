"""
The manoeuvres (Close Combat Decomposition ML-T18; CM1, ML4, MLD4, MLD5).

- **TestTheRows** -- the five rows as the book's table gives them (core
  p. 132, read in the book, MLD4); every damage string in the weapon rows,
  and Unarmed's, read as dice.
- **TestTheChoice** -- `_choose` on a `_Blow`, no dice: one, two and three
  levels; the list read from the top for every level; a row that does not
  stack taken once; a club's second *Maximise Damage* moving on; a level
  with nothing allowed lost; the critical's rows and the weapon's key.
- **TestTheArithmetic** -- each manoeuvre's effect with the dice patched:
  *Maximise Damage* at the die's top, *Impale* the higher of two rolls
  either way round, *Bypass Parry* to nothing, *Enhance Parry* to all,
  *Bypass Armour*; armour asked before the location (MLD5).
- **TestTheRecord** -- the record's `manoeuvres`: none without levels, none
  for an Evade won at the same level (MLD3), the door handed the damage the
  manoeuvre made; a critical spear against no defence (red before green).
- **TestHelpless** -- a helpless body's built critical is a critical here.
- **TestTheLines** -- ML-T15's lines say what a manoeuvre made: a parry
  enhanced to all is *PARRIED*, one bypassed to nothing a blow through.

The exchange's dice are patched as in tests/test_melee_exchange.py.
Red before green: against `88f7871` the exchange has no `manoeuvres`, the
rows and `_choose` do not exist, and a critical spear against no defence
does its plain damage.

    evennia test --settings settings.py tests.test_melee_manoeuvres
"""

from unittest import mock

from evennia.prototypes.spawner import spawn

from world import gear, melee, skillcheck
from tests.test_melee_exchange import DODGE, HEAD, _Exchange


class _Items(_Exchange):
    """Items spawned for `_Blow`s, deleted after the test."""

    def item(self, prototype_key):
        obj = spawn(prototype_key)[0]
        self.addCleanup(lambda: obj.pk and obj.delete())
        return obj

    def choose(self, blow, levels):
        """The default attack list read for `levels` levels."""
        return melee._choose(melee._standing_list(self.char1, melee.ATTACK), blow, levels)

    def blow(self, weapon, parry=None, critical=False, armoured=False):
        """A hit, its parry made when there is one."""
        return melee._Blow(weapon, parry, parry is not None, True, critical, armoured)


class TestTheRows(_Exchange):

    def test_the_table(self):
        self.assertEqual(
            {row.word: (row.side, row.critical, row.stacks, row.needs)
             for row in melee.MANOEUVRES},
            {melee.BYPASS_PARRY: (melee.ATTACK, False, True, None),
             melee.BYPASS_ARMOUR: (melee.ATTACK, True, False, None),
             melee.MAXIMISE_DAMAGE: (melee.ATTACK, True, True, None),
             melee.IMPALE: (melee.ATTACK, False, False, gear.IMPALE),
             melee.ENHANCE_PARRY: (melee.DEFENCE, False, True, None)})

    def test_every_damage_roll_reads_as_dice(self):
        dice = {key: melee._dice(row["damage"]) for key, row in gear.WEAPONS.items()}
        self.assertEqual((dice["spear"], dice["club"], melee._dice(melee.UNARMED_DAMAGE)),
                         ((1, 8), (1, 6), (1, 3)))
        self.assertTrue(all(count >= 1 for count, _ in dice.values()))

    def test_a_string_without_dice_is_refused(self):
        with self.assertRaises(ValueError):
            melee._dice("6")


class TestTheChoice(_Items):

    def test_one_level_impales_with_a_spear(self):
        _, taken = self.choose(self.blow(self.item("spear")), 1)
        self.assertEqual(taken, (melee.IMPALE,))

    def test_impale_does_not_stack(self):
        _, taken = self.choose(self.blow(self.item("spear")), 2)
        self.assertEqual(taken, (melee.IMPALE,))

    def test_two_levels_take_two_rows(self):
        blow = self.blow(self.item("club"), critical=True, armoured=True)
        blow, taken = self.choose(blow, 2)
        self.assertEqual(taken, (melee.BYPASS_ARMOUR, melee.MAXIMISE_DAMAGE))
        self.assertEqual((blow.bypass_armour, blow.maximised), (True, 1))

    def test_three_levels_bypass_a_shield_three_times(self):
        # A spear (M) against a shield (L): three steps to stop nothing.
        blow = self.blow(self.item("spear"), self.item("target_shield"), critical=True)
        blow, taken = self.choose(blow, 3)
        self.assertEqual(taken, (melee.BYPASS_PARRY,) * 3)
        self.assertEqual(blow.shift, -3)

    def test_the_list_is_read_from_the_top_for_every_level(self):
        blow = self.blow(self.item("spear"), self.item("club"), critical=True, armoured=True)
        _, taken = self.choose(blow, 2)
        self.assertEqual(taken, (melee.BYPASS_PARRY, melee.BYPASS_PARRY))

    def test_a_clubs_second_maximise_moves_on(self):
        blow, taken = self.choose(self.blow(self.item("club"), critical=True), 2)
        self.assertEqual((taken, blow.maximised), ((melee.MAXIMISE_DAMAGE,), 1))

    def test_a_level_with_nothing_allowed_is_lost(self):
        blow = self.blow(self.item("club"))
        chosen, taken = self.choose(blow, 1)
        self.assertEqual((taken, chosen), ((), blow))

    def test_no_critical_rows_without_a_critical(self):
        blow = self.blow(self.item("club"), armoured=True)
        self.assertEqual(self.choose(blow, 2)[1], ())

    def test_a_miss_changes_nothing(self):
        blow = self.blow(self.item("spear"), critical=True)._replace(hit=False)
        self.assertEqual(self.choose(blow, 2)[1], ())


class TestTheArithmetic(_Exchange):

    def test_maximise_takes_the_die_at_its_top(self):
        self.hold(self.char1, "club")
        self.drain(self.char2)
        record = self.strike(d100=(1,), dice=(2,))
        self.assertEqual((record.manoeuvres, record.rolled), ((melee.MAXIMISE_DAMAGE,), 6))

    def test_impale_takes_the_higher_second(self):
        self.hold(self.char1, "spear")
        self.drain(self.char2)
        record = self.strike(d100=(30, 99, 99), dice=(3, 7))
        self.assertEqual((record.manoeuvres, record.rolled), ((melee.IMPALE,), 8))

    def test_impale_takes_the_higher_first(self):
        self.hold(self.char1, "spear")
        self.drain(self.char2)
        record = self.strike(d100=(30, 99, 99), dice=(7, 3))
        self.assertEqual((record.manoeuvres, record.rolled), ((melee.IMPALE,), 8))

    def test_bypass_parry_leaves_a_knife_nothing(self):
        self.hold(self.char1, "club")
        self.hold(self.char2, "stone_knife", value=DODGE)
        record = self.strike(d100=(1, 30, 99, 99), dice=(4,))
        self.assertEqual((record.manoeuvres, record.parried, record.through),
                         ((melee.BYPASS_PARRY,), 0, 4))

    def test_enhance_parry_stops_all(self):
        self.hold(self.char1, "club")
        self.hold(self.char2, "stone_knife", value=DODGE)
        record = self.strike(d100=(30, 1), dice=(5,))
        self.assertEqual((record.winner, record.manoeuvres, record.parried, record.through),
                         (skillcheck.DEFENDER, (melee.ENHANCE_PARRY,), 5, 0))

    def test_bypass_armour_takes_none_off(self):
        self.hold(self.char1, "club")
        self.drain(self.char2)
        with mock.patch.object(self.char2, "armour_at", return_value=2):
            record = self.strike(d100=(1, 99, 99), dice=(2,))
        self.assertEqual((record.manoeuvres[0], record.armour, record.through),
                         (melee.BYPASS_ARMOUR, 0, 6))

    def test_armour_is_asked_before_the_location(self):
        # A helmet alone, a blow to the chest: the level is spent on nothing.
        self.hold(self.char1, "club")
        self.drain(self.char2)
        with mock.patch.object(self.char2, "armour_at",
                               side_effect=lambda where: 2 if where == "head" else 0):
            record = self.strike(d100=(1, 99, 99), dice=(2,))
        self.assertEqual((record.location, record.manoeuvres),
                         ("chest", (melee.BYPASS_ARMOUR, melee.MAXIMISE_DAMAGE)))


class TestTheRecord(_Exchange):

    def test_no_levels_no_manoeuvres(self):
        self.hold(self.char1, "club")
        self.drain(self.char2)
        record = self.strike(d100=(90,))
        self.assertEqual((record.levels, record.manoeuvres), (0, ()))

    def test_an_evade_won_at_the_same_level_gives_none(self):
        record = self.strike(d100=(30, 35))
        self.assertEqual((record.winner, record.levels, record.manoeuvres),
                         (skillcheck.DEFENDER, 0, ()))

    def test_the_door_is_handed_what_the_manoeuvre_made(self):
        self.hold(self.char1, "club")
        self.drain(self.char2)
        door = self.door(self.char2)
        self.strike(d100=(1, 99, 99), dice=(2,), where=HEAD)
        self.assertEqual(door.call_args.args[0], 6)

    def test_a_critical_spear_against_no_defence(self):
        self.hold(self.char1, "spear")
        self.drain(self.char2)
        record = self.strike(d100=(1, 99, 99), dice=(3,))
        self.assertEqual((record.levels, record.manoeuvres, record.rolled),
                         (2, (melee.MAXIMISE_DAMAGE,), 9))


class TestHelpless(_Exchange):

    def test_the_built_critical_is_a_critical(self):
        self.hold(self.char1, "club")
        self.char2.db.collapsed = True
        record = self.strike(dice=(2,))
        self.assertEqual((record.manoeuvres, record.rolled), ((melee.MAXIMISE_DAMAGE,), 6))


class TestTheLines(_Exchange):

    def setUp(self):
        super().setUp()
        self.hold(self.char1, "club")
        self.hold(self.char2, "stone_knife", value=DODGE)

    def test_a_parry_enhanced_to_all_is_parried(self):
        record = self.strike(d100=(30, 1), dice=(5,))
        self.assertEqual(melee._line(record), (melee.PARRIED, False))

    def test_a_parry_bypassed_to_nothing_lets_the_blow_through(self):
        record = self.strike(d100=(1, 30, 99, 99), dice=(4,))
        text, to_room = melee._line(record)
        self.assertEqual((text.startswith(melee.THROUGH), to_room, record.parried),
                         (True, True, 0))

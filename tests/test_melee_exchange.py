"""
The exchange: one blow between two bodies, resolved in one synchronous call
(Close Combat Decomposition ML-T13a; ML1, ML6, ML13, ML18, MLD3, MLD8).

- **TestTheAttacker** -- an empty pool strikes nothing and writes nothing;
  the attack spends one Combat Action; a style is a trait from the first
  blow (BD3).
- **TestEvade** -- an opposed test (MLD3): a miss, a win at the same level
  (no level), a win a level over, and the defender's Combat Action spent.
- **TestNoDefence** -- an empty pool is an automatic failure (p. 131): a hit
  a level over, and a miss with nobody winning.
- **TestTheParry** -- `skill_check` and `compare_levels`, the damage stopped
  by the two sizes (p. 129): all at the same size, half rounded up one
  under, none two under, none for a failed parry, and no over-100 excess.
- **TestHelpless** -- a critical with no roll (HB1): no die, two levels, the
  door handed a critical, and the defender's pool untouched.
- **TestTheDamage** -- Unarmed's 1D3 and its size, the Damage Modifier, a
  negative one floored at 0, armour that stops the blow whole, and the
  location rolled here and handed to the door by name (MLD8).
- **TestTheDoor** -- a blow that kills a rabbit, *Glancing Blow* in a
  character's answer, and the attack roll as `made`.
- **TestTheUses** -- a hit wears the weapon, a parried blow wears both, a
  miss, a dodge and a parry against a miss wear nothing (ML13).
- **TestTheStamps** -- both bodies stamped on a miss; a creature not (ML13).
- **TestTheDice** -- every weapon row's damage rolls through the contrib.

The dice are patched in three places, so each is the test's: `D100` the
d100 of `world.skillcheck`, `DICE` the Dice contrib's (weapon and Damage
Modifier), `WHERE` the 1D20 of the location in `world.melee`, and the
fumble's own die, `world.melee._fumble_die`, empty unless a test gives it
(ML-T20). A list too short for the rolls made fails the test, so an extra
roll is seen. char1
strikes and char2 is struck; both are Fresh with STR 10 and SIZ 12, a
Damage Modifier of +0, unless a test sets otherwise.
Red before green: against `3f805aa` every test errors, since `world.melee`
has no `randint`, `roll` or `exchange`; a hit on a rabbit with its Evade at
0 is the first test written.

    evennia test --settings settings.py tests.test_melee_exchange
"""

from unittest import mock

from evennia.prototypes.spawner import spawn
from evennia.utils.test_resources import EvenniaTest

from world import combat_styles, distance, gear, melee, skill_base, skillcheck, wounds

CHARACTER = "typeclasses.characters.Character"
START = 1000.0
D100 = "world.skillcheck.randint"
DICE = "evennia.contrib.rpg.dice.dice.randint"
WHERE = "world.melee.randint"
FUMBLE_DIE = "world.melee._fumble_die"
CHEST = 12          # 1D20 10-12 (p. 145)
RIGHT_ARM = 13      # 13-15
HEAD = 20           # 19-20
STRIKE = 50         # char1's skill in a test that does not set it
DODGE = 40          # char2's Evade, and her parry


class _Exchange(EvenniaTest):
    """Two Fresh bodies, a clock the test moves, and the dice in its hand."""

    character_typeclass = CHARACTER

    def setUp(self):
        super().setUp()
        self.now = START
        patches = (
            mock.patch("world.melee._now", side_effect=lambda: self.now),
            mock.patch("world.wounds._now", return_value=1_000_000.0),
            mock.patch("world.wounds.delay"),
            mock.patch("world.timed_actions.delay"),
        )
        for patcher in patches:
            patcher.start()
            self.addCleanup(patcher.stop)
        for char in (self.char1, self.char2):
            char.traits.fatigue.current = 100
            self.set_stats(char)
            char.db.respawn_location = self.room2
        self.skill(self.char1, "unarmed", STRIKE)
        self.skill(self.char2, "evade", DODGE)
        # PJ-T14's STOPP 0, val 3: a room with no `start_distance` stands
        # open, where a blow is a step first (PJ3 (4)). The fights these
        # fixtures hold are not about distance, so their rooms begin close,
        # as the den does; `tests.test_melee_step` opens them again.
        for room in (self.room1, self.room2):
            room.db.start_distance = distance.CLOSE

    def set_stats(self, char, strength=10, siz=12):
        char.stats.str.base = strength
        char.stats.siz.base = siz

    def skill(self, char, key, value):
        """Set a skill's value; a style is made a trait first."""
        if key in combat_styles.STYLES:
            skill_base.ensure_style(char, key)
        char.skills.get(key).current = value

    def hold(self, char, prototype_key, hand="right", value=None):
        """Spawn an item, take it in hand, and set its style's value."""
        obj = spawn(prototype_key)[0]
        self.addCleanup(lambda: obj.pk and obj.delete())
        obj.location = char
        taken, reason = gear.hold(char, obj, hand)
        self.assertTrue(taken, reason)                          # premise
        style = melee.fighting_with(char).style
        self.skill(char, style, STRIKE if value is None else value)
        return obj

    def rabbit(self, evade=0):
        rabbit = spawn("rabbit")[0]
        self.addCleanup(lambda: rabbit.pk and rabbit.delete())
        rabbit.location = self.room1
        rabbit.evade = evade
        return rabbit

    def drain(self, body):
        while melee.spend(body):
            pass

    def strike(self, defender=None, d100=(), dice=(), where=CHEST, attacker=None,
               fumble=()):
        """One exchange with the dice fixed; the mocks are kept for reading."""
        with mock.patch(D100, side_effect=list(d100)) as self.d100, \
                mock.patch(DICE, side_effect=list(dice)) as self.dice, \
                mock.patch(WHERE, return_value=where) as self.where, \
                mock.patch(FUMBLE_DIE, side_effect=list(fumble)) as self.fumble:
            return melee.exchange(attacker or self.char1, defender or self.char2)

    def door(self, body):
        """A spy on the body's door: it still runs."""
        spy = mock.patch.object(body, "apply_health_damage", wraps=body.apply_health_damage)
        door = spy.start()
        self.addCleanup(spy.stop)
        return door


class TestTheAttacker(_Exchange):
    def test_an_empty_pool_strikes_nothing_and_writes_nothing(self):
        club = self.hold(self.char1, "club")
        self.drain(self.char1)
        self.assertIsNone(self.strike())
        self.d100.assert_not_called()
        self.assertEqual(melee.actions_left(self.char2), melee.pool_size(self.char2))
        self.assertIsNone(self.char1.db.fought_at)
        self.assertIsNone(self.char2.db.fought_at)
        self.assertEqual(club.condition, 100)

    def test_the_attack_spends_one_combat_action(self):
        self.hold(self.char1, "club")
        self.strike(d100=(60, 30))
        self.assertEqual(melee.actions_left(self.char1), melee.pool_size(self.char1) - 1)

    def test_a_style_is_a_trait_from_the_first_blow(self):
        obj = spawn("club")[0]
        self.addCleanup(lambda: obj.pk and obj.delete())
        obj.location = self.char1
        gear.hold(self.char1, obj, "right")
        style = melee.fighting_with(self.char1).style
        self.assertIsNone(self.char1.skills.get(style))           # premise
        record = self.strike(d100=(97, 97))
        self.assertIsNotNone(self.char1.skills.get(style))
        self.assertEqual(record.style, style)


class TestEvade(_Exchange):
    def setUp(self):
        super().setUp()
        self.club = self.hold(self.char1, "club")

    def test_a_miss(self):
        record = self.strike(d100=(60, 30))
        self.assertEqual(
            (record.defence, record.hit, record.winner, record.levels, record.location,
             record.rolled, record.outcome),
            (melee.EVADE, False, skillcheck.DEFENDER, 1, None, 0, None))
        self.dice.assert_not_called()
        self.where.assert_not_called()

    def test_a_win_at_the_same_level_gives_no_level(self):
        record = self.strike(d100=(30, 20), dice=(4,))
        self.assertEqual(
            (record.hit, record.winner, record.levels, record.location, record.through),
            (True, skillcheck.ATTACKER, 0, "chest", 4))
        self.assertEqual(wounds.damage_of(self.char2), {"chest": 4})

    def test_a_win_a_level_over(self):
        record = self.strike(d100=(3, 20), dice=(4,))
        self.assertEqual((record.attack["result"], record.winner, record.levels),
                         (skillcheck.CRITICAL, skillcheck.ATTACKER, 1))

    def test_the_defender_spends_one_combat_action(self):
        record = self.strike(d100=(60, 30))
        self.assertEqual(record.defence, melee.EVADE)
        self.assertEqual(melee.actions_left(self.char2), melee.pool_size(self.char2) - 1)


class TestNoDefence(_Exchange):
    def setUp(self):
        super().setUp()
        self.hold(self.char1, "club")
        self.drain(self.char2)

    def test_a_hit_is_a_level_over_an_automatic_failure(self):
        record = self.strike(d100=(30,), dice=(4,))
        self.assertEqual(
            (record.defence, record.defended, record.hit, record.winner, record.levels,
             record.through),
            (melee.NONE, None, True, skillcheck.ATTACKER, 1, 4))

    def test_a_miss_gives_nobody_a_level(self):
        record = self.strike(d100=(60,))
        self.assertEqual((record.hit, record.winner, record.levels), (False, None, 0))


class TestTheParry(_Exchange):
    def test_the_same_size_stops_all(self):
        club = self.hold(self.char1, "club")
        parry = self.hold(self.char2, "club", value=DODGE)
        record = self.strike(d100=(30, 20), dice=(5,))
        self.assertEqual(
            (record.defence, record.parry, record.rolled, record.parried, record.through,
             record.outcome),
            (melee.PARRY, parry, 5, 5, 0, None))
        self.assertEqual(wounds.damage_of(self.char2), {})
        self.assertIs(record.weapon, club)

    def test_one_size_under_stops_half_rounded_up(self):
        self.hold(self.char1, "club")
        self.hold(self.char2, "stone_knife", value=DODGE)
        record = self.strike(d100=(30, 20), dice=(5,))
        self.assertEqual((record.parried, record.through), (3, 2))

    def test_two_sizes_under_stop_nothing(self):
        # Since ML-T17 no exchange parries two sizes under (it Evades), so
        # p. 129's third rule is held where it lives.
        shield = self.hold(self.char1, "target_shield")
        knife = self.hold(self.char2, "stone_knife", value=DODGE)
        self.assertEqual(melee._parried(5, shield, knife), 0)

    def test_a_failed_parry_stops_nothing(self):
        self.hold(self.char1, "club")
        self.hold(self.char2, "stone_knife", value=DODGE)
        record = self.strike(d100=(30, 60), dice=(5,))
        self.assertEqual((record.winner, record.levels, record.parried, record.through),
                         (skillcheck.ATTACKER, 1, 0, 5))

    def test_no_over_100_excess(self):
        self.hold(self.char1, "club", value=120)
        self.hold(self.char2, "club", value=DODGE)
        record = self.strike(d100=(30, 20), dice=(5,))
        self.assertEqual((record.attack["target"], record.defended["target"]), (120, DODGE))


class TestHelpless(_Exchange):
    def setUp(self):
        super().setUp()
        self.hold(self.char1, "club")
        self.char2.db.collapsed = True

    def test_no_die_and_a_critical_to_the_door(self):
        door = self.door(self.char2)
        record = self.strike(dice=(2,))
        self.d100.assert_not_called()
        self.assertEqual((record.defence, record.attack, record.defended, record.hit),
                         (melee.HELPLESS, None, None, True))
        made = door.call_args.kwargs["made"]
        self.assertEqual((made["result"], made["success"], made["target"], made["roll"]),
                         (skillcheck.CRITICAL, True, STRIKE, 5))

    def test_two_levels(self):
        record = self.strike(dice=(2,))
        self.assertEqual((record.winner, record.levels), (skillcheck.ATTACKER, 2))

    def test_the_defenders_pool_is_untouched(self):
        self.strike(dice=(2,))
        self.assertEqual(melee.actions_left(self.char2), melee.pool_size(self.char2))


class TestTheDamage(_Exchange):
    def test_unarmed_is_1d3_and_small(self):
        self.hold(self.char2, "stone_knife", value=DODGE)
        record = self.strike(d100=(30, 20), dice=(3,))
        self.assertEqual(self.dice.call_args_list, [mock.call(1, 3)])
        self.assertEqual((record.style, record.weapon, record.parried, record.through),
                         (None, None, 3, 0))

    def test_the_damage_modifier_is_added(self):
        self.set_stats(self.char1, strength=13, siz=13)       # 26: +1D2
        self.hold(self.char1, "club")
        record = self.strike(d100=(30, 60), dice=(4, 2))
        self.assertEqual(self.dice.call_args_list, [mock.call(1, 6), mock.call(1, 2)])
        self.assertEqual((record.rolled, record.through), (6, 6))

    def test_a_negative_modifier_floors_at_0_and_calls_no_door(self):
        self.set_stats(self.char1, strength=7, siz=3)         # 10: -1D6
        self.hold(self.char1, "club")
        door = self.door(self.char2)
        record = self.strike(d100=(30, 60), dice=(1, 6))
        self.assertEqual((record.hit, record.rolled, record.through, record.outcome),
                         (True, 0, 0, None))
        door.assert_not_called()

    def test_armour_that_stops_the_blow_whole_calls_no_door(self):
        self.hold(self.char1, "club")
        door = self.door(self.char2)
        with mock.patch.object(self.char2, "armour_at", return_value=5) as armour:
            record = self.strike(d100=(30, 60), dice=(4,))
        armour.assert_called_once_with("chest")
        self.assertEqual((record.armour, record.through, record.outcome), (5, 0, None))
        door.assert_not_called()

    def test_the_location_is_rolled_here_and_named_to_the_door(self):
        self.hold(self.char1, "club")
        door = self.door(self.char2)
        record = self.strike(d100=(30, 60), dice=(2,), where=HEAD)
        self.where.assert_called_once_with(1, 20)
        self.assertEqual(record.location, "head")
        self.assertEqual(door.call_args.kwargs["location"], "head")


class TestTheDoor(_Exchange):
    def test_a_blow_that_kills_a_rabbit(self):
        self.hold(self.char1, "club")
        rabbit = self.rabbit()
        record = self.strike(rabbit, d100=(30, 50), dice=(6,))
        self.assertTrue(record.outcome["dies"])
        self.assertFalse(rabbit.pk)
        self.assertTrue(any(obj.key == "rabbit corpse" for obj in self.room1.contents))

    def test_glancing_blow_is_in_a_characters_answer(self):
        self.hold(self.char1, "club")
        heavy = 2 * wounds.maxima_of(self.char2)["right_arm"] + 2
        record = self.strike(d100=(30, 60, 98), dice=(heavy,), where=RIGHT_ARM)
        (wound,) = record.outcome["wounds"]
        self.assertEqual((wound["location"], wound["glancing"]), ("right_arm", True))

    def test_the_attack_roll_is_made(self):
        self.hold(self.char1, "club")
        door = self.door(self.char2)
        record = self.strike(d100=(30, 60), dice=(2,))
        self.assertIs(door.call_args.kwargs["made"], record.attack)
        self.assertIs(door.call_args.kwargs["source"], self.char1)


class TestTheUses(_Exchange):
    def setUp(self):
        super().setUp()
        self.club = self.hold(self.char1, "club")

    def test_a_hit_wears_the_weapon(self):
        self.strike(self.rabbit(), d100=(30, 50), dice=(1,))
        self.assertEqual(self.club.condition, 99)

    def test_a_parried_blow_wears_both(self):
        knife = self.hold(self.char2, "stone_knife", value=DODGE)
        before = knife.condition
        self.strike(d100=(30, 20), dice=(5,))
        self.assertEqual((self.club.condition, knife.condition), (99, before - 1))

    def test_a_miss_and_a_dodge_wear_nothing(self):
        self.strike(d100=(60, 30))
        self.now += melee.ROUND_SECONDS
        self.strike(d100=(30, 3))
        self.assertEqual(self.club.condition, 100)

    def test_a_parry_against_a_miss_wears_nothing(self):
        knife = self.hold(self.char2, "stone_knife", value=DODGE)
        before = knife.condition
        self.strike(d100=(60, 20))
        self.assertEqual((self.club.condition, knife.condition), (100, before))


class TestTheStamps(_Exchange):
    def test_both_are_stamped_on_a_miss(self):
        self.hold(self.char1, "club")
        self.strike(d100=(60, 30))
        self.assertTrue(gear.fought_since(self.char1, 5))
        self.assertTrue(gear.fought_since(self.char2, 5))

    def test_a_creature_is_not(self):
        self.hold(self.char1, "club")
        rabbit = self.rabbit()
        self.strike(rabbit, d100=(60, 50))
        self.assertTrue(gear.fought_since(self.char1, 5))
        self.assertIsNone(rabbit.db.fought_at)


class TestTheDice(_Exchange):
    def test_every_weapon_row_rolls(self):
        for key, row in gear.WEAPONS.items():
            with self.subTest(weapon=key):
                self.assertGreaterEqual(melee.roll(row["damage"]), 1)

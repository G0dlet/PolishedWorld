"""
The fumble table, and what a fumble costs in time (Close Combat
Decomposition ML-T20; ML9, MLD7, ML5), what it does to gear (ML-T21;
MLD1, OQ-ML6), and *Hit Ally*, a blow on oneself while PV1 stands (ML-T22).

- **TestTheTable** -- the nine rows of core p. 130, row for row; every face
  of the 1D20 falls on one row; which rows are built.
- **TestTheRoll** -- *Stumble* taken with its 1D3 (Dangerous Rooms
  DR-T21); a row not built is rolled again, on a row planted unbuilt, since
  every row is built; *Unlucky* gives two rows and *Doomed* three, a 19 or a 20 inside them
  rolled again; a body with no pool rolls both built rows again; the
  guard keeps what was done and logs.
- **TestFalter** -- the next attack put off a beat, the pool untouched,
  and the body still defends (MLD7).
- **TestLoseBalance** -- 1D3 from the pool, never below 0, and the defence
  goes with it (MLD7).
- **TestWhoRolls** -- a fumbled attack, parry and Evade roll it, the
  attacker's first; a body that rolls no table, planted, and a plain
  failure roll nothing (ML9). A creature's table is DR-T25's
  (tests/test_fight_creature_fumbles.py).
- **TestTheLines** -- a row's line to the two after the exchange's own, not
  to the room; *Doomed* has none of its own (ML5).
- **TestDropWeapon** -- the item to the ground of the room, the hand read
  empty with no write to `db.hands` here, anyone's to take; a shield, empty
  hands and no room roll again; a staff falls whole; the next blow Unarmed.
- **TestDamageWeapon** -- the item's own dice past its Armour Points, the
  parrying item's when parried, a fumbled parry's own; a broken club and the
  next blow Unarmed; a broken club not struck or dropped again in a *Doomed*.
- **TestLoseArmour** -- a bare location rolled again, the piece kept by its
  bearer; a piece on three locations off whole; the outermost first; no
  armour rolls again.
- **TestTheGearLines** -- only *Drop Weapon* reaches the room; `GIVES_WAY`
  after *Damage Weapon* and after a use that breaks the weapon (ML13, ML19).
- **TestHitAlly** -- the blow and the door's arguments, `made` None; the
  Damage Modifier; Unarmed after a drop or a break; armour that stops it
  opens no door; a vital Major Wound as the door answers it, with no test;
  *Glancing Blow* the door's own; no lesson; rolled again while player
  against player is open; the target's door first; a body the target's
  door moved is not struck.
- **TestTheSelfBlowLines** -- one line to the room, in each reader's form;
  the glance; none when the body has spoken; the room the beat hands in.

The table's die is the fumble's own, `world.fight._fumble_die`, given by
the test through `strike`'s `fumble` or `roll`'s faces; a list too short
for the dice rolled fails the test. char1's pool is 2. *Damage Weapon*
rolls an item's dice through the Dice contrib (`DICE`), as a blow does.
Red before green: against `803cb5a` every test errors, since the module
has no `FUMBLES`, `_fumble_die` or `_roll_fumble`.

    evennia test --settings settings.py tests.test_fight_fumbles
"""

from unittest import mock

from evennia.prototypes.spawner import spawn
from evennia.utils.create import create_object

from world import gear, haven, hero_points, fight, wounds
from world.body import LOCATIONS
from tests.test_fight_beat import heard
from tests.test_fight_exchange import (
    CHARACTER, CHEST, DICE, DODGE, HEAD, RIGHT_ARM, START, _Exchange)

FUMBLE_DIE = "world.fight._fumble_die"
ROLL = "world.fight._roll_fumble"
LOGGER = "world.fight.logger"

# Core p. 130, *Close Combat Fumble Table*, read in the book.
BOOK = [
    ("falter", 1, 3),
    ("drop weapon", 4, 6),
    ("lose balance", 7, 9),
    ("damage weapon", 10, 12),
    ("stumble", 13, 14),
    ("lose armour", 15, 16),
    ("hit ally", 17, 18),
    ("unlucky", 19, 19),
    ("doomed", 20, 20),
]
# Every row is built since DR-T21, *Stumble* last; ML9's rule that a row not
# built is rolled again is held on *Stumble*'s faces with its row planted
# unbuilt (`unbuilt`). Drop Weapon, Damage Weapon and Lose Armour (ML-T21)
# cannot apply with no item and no armour. Hit Ally is built (ML-T22) and
# always applies while PV1 stands.
NOT_BUILT = (13, 14)
LOSE_ARMOUR_FACE = 15     # char1 wears nothing: rolled again


def cap(text):
    return text[0].upper() + text[1:]


class _Fumbles(_Exchange):
    """char1 and char2 Fresh."""

    def roll(self, *faces, body=None, item=None, against=None):
        """
        One fumble of `body` (char1) on the table, with the faces given: the
        words, and the blows on itself kept in `self.blows` (ML-T22).
        """
        with mock.patch(FUMBLE_DIE, side_effect=list(faces)) as self.die:
            words, self.blows = fight._roll_fumble(fight._Fumbled(
                body or self.char1, self.char2, fight.ATTACK, item, against))
        return words

    def unbuilt(self):
        """*Stumble*'s row planted unbuilt, as it stood before DR-T21."""
        rows = tuple(row._replace(applies=None, apply=None) if row.word == fight.STUMBLE
                     else row for row in fight.FUMBLES)
        return mock.patch.object(fight, "FUMBLES", rows)

    def wear(self, prototype_key, char=None):
        """Spawn a piece of armour and put it on char1."""
        char = char or self.char1
        piece = spawn(prototype_key)[0]
        self.addCleanup(lambda: piece.pk and piece.delete())
        piece.location = char
        self.assertTrue(piece.wear(char, True, quiet=True))      # premise
        return piece


class TestTheTable(_Fumbles):

    def test_the_rows_as_printed(self):
        self.assertEqual([(row.word, row.low, row.high) for row in fight.FUMBLES], BOOK)

    def test_every_face_falls_on_one_row(self):
        for face in range(1, 21):
            covering = [row.word for row in fight.FUMBLES if row.low <= face <= row.high]
            self.assertEqual(covering, [fight._fumble_row(face).word], face)

    def test_what_is_built(self):
        built = {row.word: (row.again, row.apply is not None) for row in fight.FUMBLES}
        self.assertEqual(built, {
            "falter": (0, True), "drop weapon": (0, True), "lose balance": (0, True),
            "damage weapon": (0, True), "stumble": (0, True), "lose armour": (0, True),
            "hit ally": (0, True), "unlucky": (2, False), "doomed": (3, False)})


class TestTheRoll(_Fumbles):

    def test_stumble_is_taken_with_its_die(self):
        # DR-T21: no longer rolled again; the 2 is its 1D3.
        self.assertEqual(self.roll(13, 2), (fight.STUMBLE,))
        self.assertEqual((self.die.call_count, self.blows), (2, (2,)))

    def test_every_row_not_built_is_rolled_again(self):
        # MLM89: a row not built carried out as nothing.
        with self.unbuilt():
            self.assertEqual(self.roll(*NOT_BUILT, 1), (fight.FALTER,))
        self.assertEqual(self.die.call_count, len(NOT_BUILT) + 1)

    def test_unlucky_gives_two_rows(self):
        self.assertEqual(self.roll(19, 1, 8, 2),
                         (fight.UNLUCKY, fight.FALTER, fight.LOSE_BALANCE))

    def test_doomed_gives_three_rows(self):
        # MLM92: Doomed rolling twice.
        self.assertEqual(self.roll(20, 1, 2, 7, 1),
                         (fight.DOOMED, fight.FALTER, fight.FALTER, fight.LOSE_BALANCE))

    def test_a_nineteen_inside_doomed_is_rolled_again(self):
        self.assertEqual(self.roll(20, 19, 1, 2, 3),
                         (fight.DOOMED, fight.FALTER, fight.FALTER, fight.FALTER))

    def test_a_twenty_inside_unlucky_is_rolled_again(self):
        # MLM93: a 20 inside Unlucky carried out.
        self.assertEqual(self.roll(19, 20, 1, 2),
                         (fight.UNLUCKY, fight.FALTER, fight.FALTER))

    def test_a_body_with_no_pool_rolls_both_built_rows_again(self):
        with mock.patch.object(self.char1, "combat_actions_max", return_value=0), \
                mock.patch(LOGGER) as logger:
            self.assertEqual(self.roll(*[1, 8] * 50), ())
        self.assertEqual(logger.log_err.call_count, 1)

    def test_the_guard_keeps_what_was_done(self):
        with mock.patch(LOGGER) as logger:
            taken = self.roll(19, 1, *[LOSE_ARMOUR_FACE] * (fight.FUMBLE_ROLLS - 2))
        self.assertEqual((taken, self.die.call_count, logger.log_err.call_count),
                         ((fight.UNLUCKY, fight.FALTER), fight.FUMBLE_ROLLS, 1))


class TestFalter(_Fumbles):

    def test_the_next_attack_is_put_off_a_beat(self):
        self.roll(2)
        self.assertEqual(self.char1.ndb.melee_hold_until,
                         START + fight.beat_seconds(self.char1))

    def test_the_pool_is_untouched(self):
        # MLM90: Falter taken from the pool.
        self.roll(2)
        self.assertEqual(fight.actions_left(self.char1), fight.pool_size(self.char1))

    def test_the_body_still_defends(self):
        self.roll(2, body=self.char2)
        record = self.strike(d100=(80, 50))
        self.assertEqual(record.defence, fight.EVADE)


class TestLoseBalance(_Fumbles):

    def test_one_d_three_from_the_pool(self):
        # MLM91: a fixed 1.
        self.roll(8, 2)
        self.assertEqual(fight.actions_left(self.char1), 0)

    def test_never_below_nought(self):
        self.roll(8, 3)
        self.assertEqual(fight.actions_left(self.char1), 0)
        self.assertIsNone(self.char1.ndb.melee_hold_until)

    def test_the_defence_goes_with_it(self):
        self.roll(8, 2, body=self.char2)
        record = self.strike(d100=(80,))
        self.assertEqual(record.defence, fight.NONE)


class TestWhoRolls(_Fumbles):

    def rolled(self, **strike):
        """The exchange and every `_Fumbled` the table was rolled for."""
        with mock.patch(ROLL, wraps=fight._roll_fumble) as table:
            record = self.strike(**strike)
        return record, [call.args[0] for call in table.call_args_list]

    def test_a_fumbled_attack(self):
        self.drain(self.char2)
        record, fumbled = self.rolled(d100=(99,), fumble=(2,))
        self.assertEqual((record.attacker_fumbles, record.defender_fumbles),
                         ((fight.FALTER,), ()))
        self.assertEqual(fumbled, [fight._Fumbled(self.char1, self.char2, fight.ATTACK, None)])

    def test_a_fumbled_parry(self):
        knife = self.hold(self.char2, "stone_knife", value=DODGE)
        record, fumbled = self.rolled(d100=(80, 99), fumble=(2,))
        self.assertEqual((record.defence, record.defender_fumbles),
                         (fight.PARRY, (fight.FALTER,)))
        self.assertEqual(fumbled, [fight._Fumbled(self.char2, self.char1, fight.PARRY, knife)])

    def test_a_fumbled_evade(self):
        record, fumbled = self.rolled(d100=(80, 99), fumble=(2,))
        self.assertEqual((record.defence, record.defender_fumbles),
                         (fight.EVADE, (fight.FALTER,)))
        self.assertEqual(fumbled, [fight._Fumbled(self.char2, self.char1, fight.EVADE, None)])

    def test_both_the_attackers_first(self):
        record = self.strike(d100=(99, 99), fumble=(2, 8, 1))
        self.assertEqual((record.attacker_fumbles, record.defender_fumbles),
                         ((fight.FALTER,), (fight.LOSE_BALANCE,)))

    def test_a_body_that_rolls_no_table_rolls_nothing(self):
        # MLM94: the gate taken away. ML9's old state planted, since a
        # creature rolls its own table from DR-T25. No face is given.
        rabbit = self.rabbit(evade=50)
        with mock.patch.object(rabbit, "rolls_fumble_table", return_value=False):
            record = self.strike(defender=rabbit, d100=(80, 99))
        self.assertEqual((record.defence, record.defended["result"], record.defender_fumbles),
                         (fight.EVADE, "fumble", ()))

    def test_a_plain_failure_rolls_nothing(self):
        self.drain(self.char2)
        record = self.strike(d100=(98,))
        self.assertEqual((record.attack["result"], record.attacker_fumbles), ("failure", ()))


class _Lines(_Fumbles):
    """char3 a stranger in the room, and the lines each body reads."""

    def setUp(self):
        super().setUp()
        self.char3 = create_object(CHARACTER, key="Char3", location=self.room1,
                                   home=self.room1)

    def say(self, record):
        with heard(self.char1, self.char2, self.char3) as seen:
            fight._say(self.char1, self.char2, record, self.room1)
        return seen

    def name(self, body, reader):
        return body.name_in_sentence(reader)


class TestTheLines(_Lines):

    def test_falter_to_the_two_after_the_exchange(self):
        c1, c2 = self.char1, self.char2
        self.drain(c2)
        seen = self.say(self.strike(d100=(99,), fumble=(2,)))
        self.assertEqual(seen[c1], [f"You strike at {self.name(c2, c1)} and miss.",
                                    "You falter and lose the moment."])
        self.assertEqual(seen[c2], [f"{cap(self.name(c1, c2))} strikes at you and misses.",
                                    f"{cap(self.name(c1, c2))} falters and loses the moment."])
        self.assertEqual(seen[self.char3], [])

    def test_lose_balance_to_the_two(self):
        c1, c2 = self.char1, self.char2
        seen = self.say(self.strike(d100=(80, 99), fumble=(8, 1)))
        self.assertEqual(seen[c1][1:], [f"{cap(self.name(c2, c1))} stumbles, off balance."])
        self.assertEqual(seen[c2][1:], ["You stumble, off balance."])
        self.assertEqual(seen[self.char3], [])

    def test_doomed_has_no_line_of_its_own(self):
        self.drain(self.char2)
        seen = self.say(self.strike(d100=(99,), fumble=(20, 1, 2, 3)))
        self.assertEqual(seen[self.char1][1:], ["You falter and lose the moment."] * 3)


class TestDropWeapon(_Fumbles):

    def test_the_club_lies_in_the_room_and_the_hand_reads_empty(self):
        # MLM95: the drop left with the bearer. MLM97: `db.hands` written here.
        club = self.hold(self.char1, "club")
        self.assertEqual(self.roll(5, item=club), (fight.DROP_WEAPON,))
        self.assertEqual(club.location, self.room1)
        self.assertEqual(self.char1.attributes.get("hands"), {"right": club})
        self.assertIsNone(gear.held(self.char1)["right"])

    def test_another_may_take_it_up(self):
        club = self.hold(self.char1, "club")
        self.roll(5, item=club)
        self.assertEqual((club.location, club.access(self.char2, "get")),
                         (self.char2.location, True))

    def test_a_shields_fumbled_parry_rolls_again(self):
        # MLM96: a shield dropped.
        shield = self.hold(self.char2, "target_shield", hand="left", value=DODGE)
        record = self.strike(d100=(80, 99), fumble=(5, 2))
        self.assertEqual((record.defence, record.defender_fumbles),
                         (fight.PARRY, (fight.FALTER,)))
        self.assertEqual(gear.held(self.char2)["left"], shield)

    def test_empty_hands_and_no_room_roll_again(self):
        with self.subTest("empty hands"):
            self.assertEqual(self.roll(5, 2), (fight.FALTER,))
        club = self.hold(self.char1, "club")
        self.char1.location = None
        with self.subTest("no room"):
            self.assertEqual(self.roll(5, 2, item=club), (fight.FALTER,))
            self.assertEqual(gear.held(self.char1)["right"], club)

    def test_a_staff_falls_whole(self):
        staff = self.hold(self.char1, "quarterstaff")
        self.roll(5, item=staff)
        self.assertEqual((staff.location, gear.held(self.char1)),
                         (self.room1, {"right": None, "left": None}))

    def test_the_next_blow_is_unarmed(self):
        self.hold(self.char1, "club")
        self.drain(self.char2)
        self.strike(d100=(99,), fumble=(5,))
        record = self.strike(d100=(98,))
        self.assertEqual((record.style, record.weapon), (None, None))


class TestDamageWeapon(_Fumbles):

    def test_its_own_dice_past_its_armour_points(self):
        # 3 is under the club's 4 AP: 100 x 3 / 4 off all the same (OQ-ML6).
        club = self.hold(self.char1, "club")
        self.drain(self.char2)
        record = self.strike(d100=(99,), fumble=(11,), dice=(3,))
        self.assertEqual(record.attacker_fumbles, (fight.DAMAGE_WEAPON,))
        self.assertEqual((club.condition, self.dice.call_args_list), (25, [mock.call(1, 6)]))

    def test_the_parrying_knifes_dice_and_the_club_takes_them(self):
        # MLM99: Damage Weapon on the opponent's item.
        club = self.hold(self.char1, "club")
        knife = self.hold(self.char2, "stone_knife", value=DODGE)
        before = knife.condition
        record = self.strike(d100=(99, 80), fumble=(11,), dice=(2,))
        self.assertEqual(record.defence, fight.PARRY)
        self.assertEqual((club.condition, knife.condition, self.dice.call_args_list),
                         (50, before, [mock.call(1, 3)]))

    def test_a_fumbled_parry_takes_its_own_dice(self):
        self.hold(self.char1, "club")
        knife = self.hold(self.char2, "stone_knife", value=DODGE)
        before = knife.condition
        record = self.strike(d100=(98, 99), fumble=(11,), dice=(1,))
        self.assertEqual(record.defender_fumbles, (fight.DAMAGE_WEAPON,))
        self.assertEqual((knife.condition, self.dice.call_args_list),
                         (before - 25, [mock.call(1, 3)]))

    def test_a_broken_club_and_the_next_blow_unarmed(self):
        club = self.hold(self.char1, "club")
        self.drain(self.char2)
        self.strike(d100=(99,), fumble=(11,), dice=(4,))
        record = self.strike(d100=(98,))
        self.assertEqual((club.condition, record.style, record.weapon), (0, None, None))
        self.assertEqual(fight.fighting_with(self.char1).outside, (club,))

    def test_a_broken_club_is_not_struck_or_dropped_again(self):
        club = self.hold(self.char1, "club")
        with mock.patch(DICE, side_effect=[4]):
            taken = self.roll(20, 11, 11, 5, 2, 1, item=club)
        self.assertEqual(taken, (fight.DOOMED, fight.DAMAGE_WEAPON,
                                 fight.FALTER, fight.FALTER))
        self.assertEqual((club.condition, gear.held(self.char1)["right"]), (0, club))


class TestLoseArmour(_Fumbles):

    def test_a_bare_location_is_rolled_again_and_the_piece_kept(self):
        # MLM98: the piece dropped to the room.
        helm = self.wear("bone_helm")
        self.assertEqual(self.roll(15, 12, 20), (fight.LOSE_ARMOUR,))
        self.assertEqual((helm.db.worn, helm.location, self.die.call_count),
                         (False, self.char1, 3))

    def test_a_piece_on_three_locations_comes_off_whole(self):
        trews = self.wear("soft_leather_trews")
        self.roll(15, 8)
        self.assertFalse(trews.db.worn)
        self.assertEqual({where: gear.armour_at(self.char1, where) for where in LOCATIONS},
                         dict.fromkeys(LOCATIONS, 0))

    def test_the_outermost_first(self):
        cuirass = self.wear("linen_cuirass")
        hauberk = self.wear("hard_leather_hauberk")
        self.roll(15, 11)
        self.assertEqual((hauberk.db.worn, bool(cuirass.db.worn)), (False, True))

    def test_no_armour_rolls_again(self):
        self.assertEqual(self.roll(15, 2), (fight.FALTER,))
        self.assertEqual(self.die.call_count, 2)


class TestTheGearLines(_Lines):

    def test_only_the_drop_reaches_the_room(self):
        c1, c2, c3 = self.char1, self.char2, self.char3
        club = self.hold(c1, "club")
        self.wear("bone_helm")
        self.drain(c2)
        # Doomed: Damage Weapon, Lose Armour (the head), Drop Weapon.
        seen = self.say(self.strike(d100=(99,), fumble=(20, 11, 15, 20, 5), dice=(1,)))
        self.assertEqual(seen[c1][1:], [
            f"The {club.get_display_name(c1)} jars hard in your grip.",
            "A strap gives, and you lose a piece of armour.",
            f"You lose hold of the {club.get_display_name(c1)}, and it falls to the ground."])
        self.assertEqual(seen[c2][1:], [
            f"The {club.get_display_name(c2)} jars hard in {self.name(c1, c2)}'s grip.",
            f"A strap gives, and {self.name(c1, c2)} loses a piece of armour.",
            f"{cap(self.name(c1, c2))} loses hold of the {club.get_display_name(c2)}, "
            "and it falls to the ground."])
        self.assertEqual(seen[c3], [
            f"{cap(self.name(c1, c3))} loses hold of the {club.get_display_name(c3)}, "
            "and it falls to the ground."])

    def test_gives_way_after_damage_weapon(self):
        c1, c2 = self.char1, self.char2
        club = self.hold(c1, "club")
        self.drain(c2)
        seen = self.say(self.strike(d100=(99,), fumble=(11,), dice=(4,)))
        line = f"The {club.get_display_name(c1)} cracks and gives way."
        self.assertEqual((seen[c1][-1], seen[c2][-1], seen[self.char3]),
                         (line, line, []))

    def test_gives_way_when_a_hit_wears_it_through(self):
        c1, c2 = self.char1, self.char2
        club = self.hold(c1, "club")
        club.condition = 1
        self.drain(c2)
        seen = self.say(self.strike(d100=(50,), dice=(1,)))
        line = f"The {club.get_display_name(c1)} cracks and gives way."
        # The attacker's lesson may follow (ML20).
        self.assertEqual(club.condition, 0)
        self.assertIn(line, seen[c1])
        self.assertIn(line, seen[c2])
        self.assertNotIn(line, seen[self.char3])


class _SelfBlows(_Fumbles):
    """A blow on oneself, the door's helpers (ML-T22)."""

    def hurt(self, location, short_of):
        """Damage on char1's `location`, `short_of` points before a Major Wound."""
        maximum = wounds.maxima_of(self.char1)[location]
        self.char1.db.body_damage = {location: 2 * maximum - short_of}

    def no_glancing(self):
        """The switch off, as `hero glancing off` stores it (HE3)."""
        self.char1.db.hero_glancing_off = True


class TestHitAlly(_SelfBlows):

    def test_the_blow_and_the_doors_arguments(self):
        # MLM100: a `made` handed to the door. MLM102: the blow on the target.
        self.hold(self.char1, "club")
        self.drain(self.char2)
        own, theirs = self.door(self.char1), self.door(self.char2)
        record = self.strike(d100=(99,), fumble=(17, CHEST), dice=(4,))
        self.assertEqual(record.attacker_fumbles, (fight.HIT_ALLY,))
        own.assert_called_once_with(4, location="chest", source=self.char1, made=None,
                                    quiet_clock=True)
        theirs.assert_not_called()
        (blow,) = record.attacker_blows
        self.assertEqual((blow.location, blow.rolled, blow.armour, blow.through),
                         ("chest", 4, 0, 4))
        self.assertEqual((blow.outcome, self.dice.call_args_list),
                         ({"dies": False, "wounds": []}, [mock.call(1, 6)]))

    def test_the_damage_modifier_is_added(self):
        self.set_stats(self.char1, strength=13, siz=13)       # 26: +1D2
        club = self.hold(self.char1, "club")
        with mock.patch(DICE, side_effect=[4, 2]) as dice:
            self.roll(17, CHEST, item=club)
        self.assertEqual(dice.call_args_list, [mock.call(1, 6), mock.call(1, 2)])
        self.assertEqual(self.blows[0].rolled, 6)

    def test_a_dropped_club_strikes_unarmed(self):
        club = self.hold(self.char1, "club")
        with mock.patch(DICE, side_effect=[3]) as dice:
            taken = self.roll(20, 5, 17, CHEST, 2, item=club)
        self.assertEqual(taken, (fight.DOOMED, fight.DROP_WEAPON,
                                 fight.HIT_ALLY, fight.FALTER))
        self.assertEqual((dice.call_args_list, self.blows[0].rolled),
                         ([mock.call(1, 3)], 3))

    def test_a_broken_club_strikes_unarmed(self):
        club = self.hold(self.char1, "club")
        club.condition = 0
        with mock.patch(DICE, side_effect=[2]) as dice:
            self.roll(17, CHEST, item=club)
        self.assertEqual(dice.call_args_list, [mock.call(1, 3)])

    def test_armour_that_stops_it_opens_no_door(self):
        # MLM101: the armour not read.
        self.hold(self.char1, "club")
        self.wear("bone_helm")
        helm = gear.armour_at(self.char1, "head")
        self.drain(self.char2)
        door = self.door(self.char1)
        record = self.strike(d100=(99,), fumble=(17, HEAD), dice=(helm,))
        door.assert_not_called()
        self.assertEqual(record.attacker_blows,
                         (fight.SelfBlow("head", helm, helm, 0, None),))

    def test_a_vital_major_wound_as_the_door_answers_it(self):
        # No `made`, no test (OQ-WN1): knocked out with the clock, no death at once.
        self.no_glancing()
        self.hurt("head", 1)
        self.drain(self.char2)
        record = self.strike(d100=(99,), fumble=(17, HEAD), dice=(1,))
        outcome = record.attacker_blows[0].outcome
        (wound,) = outcome["wounds"]
        self.assertEqual((outcome["dies"], wound["level"], wound["unconscious"], wound["clock"]),
                         (False, wounds.MAJOR, True, True))
        self.assertEqual(self.char1.location, self.room1)

    def test_glancing_blow_is_the_doors_own(self):
        self.hurt("right_arm", 1)
        self.drain(self.char2)
        record = self.strike(d100=(99,), fumble=(17, RIGHT_ARM), dice=(1,))
        (wound,) = record.attacker_blows[0].outcome["wounds"]
        self.assertEqual((wound["glancing"], hero_points.points(self.char1)),
                         (True, hero_points.START - 1))

    def test_no_test_and_no_lesson(self):
        self.hurt("right_arm", 3)
        self.drain(self.char2)
        with mock.patch.object(self.char1, "attempt_skill_improvement") as improve:
            record = self.strike(d100=(99,), fumble=(17, RIGHT_ARM), dice=(1,))
        (wound,) = record.attacker_blows[0].outcome["wounds"]
        self.assertEqual((wound["level"], wound["test"], wound["state"]),
                         (wounds.SERIOUS, None, None))
        improve.assert_not_called()

    def test_rolled_again_while_player_against_player_is_open(self):
        with mock.patch.object(haven, "PVP_ENABLED", True):
            self.assertEqual(self.roll(17, 2), (fight.FALTER,))
        self.assertEqual((self.die.call_count, self.blows), (2, ()))

    def test_the_targets_door_first(self):
        self.hold(self.char1, "club")
        self.hold(self.char2, "stone_knife", value=DODGE)
        door = self.door(self.char2)
        record = self.strike(d100=(30, 99), fumble=(17, CHEST), dice=(1, 2))
        self.assertEqual(record.defender_fumbles, (fight.HIT_ALLY,))
        self.assertEqual([(call.kwargs["source"], call.kwargs["made"]) for call in door.call_args_list],
                         [(self.char1, record.attack), (self.char2, None)])

    def test_a_body_the_targets_door_moved_is_not_struck(self):
        self.hold(self.char1, "club")
        self.hold(self.char2, "stone_knife", value=DODGE)
        real = self.char2.apply_health_damage

        def moved(*args, **kwargs):
            answer = real(*args, **kwargs)
            self.char2.location = self.room2
            return answer

        with mock.patch.object(self.char2, "apply_health_damage", side_effect=moved) as door:
            record = self.strike(d100=(30, 99), fumble=(17, CHEST), dice=(1, 2))
        self.assertEqual(door.call_count, 1)
        self.assertIsNone(record.defender_blows[0].outcome)


class TestTheSelfBlowLines(_Lines, _SelfBlows):

    def heard_self(self, record):
        """What each of the three reads after the exchange's own line."""
        seen = self.say(record)
        return {who: seen[who][1:] for who in (self.char1, self.char2)} | {
            self.char3: seen[self.char3]}

    def test_one_line_to_the_room(self):
        c1, c2, c3 = self.char1, self.char2, self.char3
        self.drain(c2)
        seen = self.heard_self(self.strike(d100=(99,), fumble=(17, CHEST), dice=(1,)))
        self.assertEqual(seen[c1], ["You catch yourself with a wild stroke."])
        self.assertEqual(seen[c2], [f"{cap(self.name(c1, c2))} catches themselves "
                                    "with a wild stroke."])
        self.assertEqual(seen[c3], [f"{cap(self.name(c1, c3))} catches themselves "
                                    "with a wild stroke."])

    def test_the_glance(self):
        c1 = self.char1
        self.wear("bone_helm")
        self.drain(self.char2)
        seen = self.heard_self(self.strike(d100=(99,), fumble=(17, HEAD), dice=(1,)))
        self.assertEqual(seen[c1], ["You catch yourself with a wild stroke, "
                                    "but the blow glances off."])
        self.assertEqual(len(seen[self.char3]), 1)

    def test_none_when_the_body_has_spoken(self):
        self.no_glancing()
        self.hurt("head", 1)
        self.drain(self.char2)
        record = self.strike(d100=(99,), fumble=(17, HEAD), dice=(1,))
        seen = self.say(record)
        for who in (self.char1, self.char2, self.char3):
            self.assertFalse([line for line in seen[who] if "wild stroke" in line], who)

    def test_the_blood_comes_after_the_wild_stroke(self):
        self.no_glancing()
        self.hurt("right_arm", 1)
        self.drain(self.char2)
        with heard(self.char1) as early:
            record = self.strike(d100=(99,), fumble=(17, RIGHT_ARM), dice=(1,))
        blood = "Blood comes fast, and it will not stop on its own."
        self.assertNotIn(blood, early[self.char1])
        self.assertIn("right_arm", wounds.clocks_of(self.char1))     # premise
        self.assertEqual(self.heard_self(record)[self.char1],
                         ["You catch yourself with a wild stroke.", blood])

    def test_the_room_the_beat_hands_in(self):
        c1, c3 = self.char1, self.char3
        self.drain(self.char2)
        record = self.strike(d100=(99,), fumble=(17, CHEST), dice=(1,))
        c1.location = self.room2
        seen = self.say(record)
        self.assertEqual(seen[c3], [f"{cap(self.name(c1, c3))} catches themselves "
                                    "with a wild stroke."])

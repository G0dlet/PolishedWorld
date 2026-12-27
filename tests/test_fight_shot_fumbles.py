"""
A fumbled shot rolls the book's Ranged Weapon Fumbles (Projectiles
Decomposition PJ-T22; Combat Design PJ10 (2), (3), ML9's Rev 30 note).

`world.fight.RANGED_FUMBLES` is a third table in `FUMBLES`'s form, chosen
by the act and not by the body: a character's fumbled shot rolls it, a
fumbled blow, parry or Evade the body's own table as before.

- **TestTheTable** -- the nine rows of core p. 131, row for row; every
  face of the 1D20 falls on one row; which rows are built.
- **TestWhichTable** -- a fumbled shot rolls the ranged table, never a row
  of the close one; the act reaches the table in `_Fumbled.shot`; a blow's
  fumble and the target's fumbled Evade roll the close table as before; a
  creature's fumble rolls its own.
- **TestDisoriented** -- the next attack put off a beat, the pool left as
  the shot left it (PJ-T22's STOPP 0, val 2).
- **TestDropWeapon** -- the sling to the ground of the room (MLD1); a sling
  the shot's own wear broke is not dropped, and the row is rolled again.
- **TestSnareWeapon** -- 1D3 Combat Actions from the pool, and no hold.
- **TestLoseWeapon** -- the sling's condition 0, kept in the hand and in
  the world; `repair` mends it with leather.
- **TestDamageWeapon** -- the sling's own dice, no Damage Modifier, to its
  Hit Points ignoring its Armour Points (val 3), its own dice when a
  shield parried; a 2 breaks it.
- **TestHitAlly** -- rolled again, whether player against player is shut
  or open (val 4).
- **TestMisfire** -- the shot's damage on the shooter, its Damage
  Modifier where the row says so, the armour there taken off, through its
  door with `shot` and `made` None (val 5); a vital Major Wound's clock,
  and the `death` line it leaves reads blood after `character` (OQ-PJ7).
- **TestTheLines** -- each row's line, to the two or to the room; no
  `GIVES_WAY` after *Lose Weapon*, one after a *Damage Weapon* that breaks
  the sling (val 6).

The dice are patched as in tests/test_fight_shot.py: a d100 of 99 is a
fumble, and char2 is drained so that only the shot is rolled. char1's pool
is 2, so one is left after the shot. Red before green: against `d3c67da`
a fumbled shot is a plain miss with no row rolled (PJD18), and the module
has no `RANGED_FUMBLES`.

    evennia test --settings settings.py tests.test_fight_shot_fumbles
"""

from unittest import mock

from evennia.prototypes.spawner import spawn
from evennia.utils.create import create_object

from commands.repair_commands import CmdRepair
from tests.test_activity_log import ActivityLogMixin
from tests.test_fight_beat import heard
from tests.test_fight_exchange import CHARACTER, CHEST, DODGE, HEAD, START
from tests.test_fight_shot import _Shot
from world import creature_wounds as cw
from world import gear, haven, fight, skillcheck, wounds

FUMBLED = (99,)     # a fumble at the sling's 70 (`world/skillcheck.py`)
ROLL = "world.fight._roll_fumble"

# Core p. 131, *Ranged Weapon Fumbles*, read in the book.
BOOK = [
    ("disoriented", 1, 3),
    ("drop weapon", 4, 6),
    ("snare weapon", 7, 9),
    ("lose weapon", 10, 12),
    ("damage weapon", 13, 14),
    ("hit ally", 15, 16),
    ("misfire", 17, 18),
    ("bedevilled", 19, 19),
    ("damned", 20, 20),
]


def cap(text):
    return text[0].upper() + text[1:]


class _ShotFumbles(_Shot):
    """char1 shoots at a drained char2 and fumbles, the table's faces given."""

    def fumbled(self, *faces, dice=(), defender=None):
        if defender is None:
            self.drain(self.char2)
        record = self.shoot(defender, d100=FUMBLED, fumble=faces, dice=dice)
        self.assertEqual(record.attack["result"], skillcheck.FUMBLE)    # premise
        return record


class TestTheTable(_ShotFumbles):

    def test_the_rows_as_printed(self):
        self.assertEqual([(row.word, row.low, row.high) for row in fight.RANGED_FUMBLES],
                         BOOK)

    def test_every_face_falls_on_one_row(self):
        for face in range(1, 21):
            covering = [row.word for row in fight.RANGED_FUMBLES
                        if row.low <= face <= row.high]
            self.assertEqual(covering,
                             [fight._fumble_row(face, fight.RANGED_FUMBLES).word], face)

    def test_what_is_built(self):
        built = {row.word: (row.again, row.apply is not None)
                 for row in fight.RANGED_FUMBLES}
        self.assertEqual(built, {
            "disoriented": (0, True), "drop weapon": (0, True),
            "snare weapon": (0, True), "lose weapon": (0, True),
            "damage weapon": (0, True), "hit ally": (0, False),
            "misfire": (0, True), "bedevilled": (2, False), "damned": (3, False)})


class TestWhichTable(_ShotFumbles):

    def test_a_fumbled_shot_rolls_the_ranged_table(self):
        with mock.patch(ROLL, wraps=fight._roll_fumble) as table:
            record = self.fumbled(2)
        self.assertEqual((record.hit, record.attacker_fumbles), (False, (fight.DISORIENTED,)))
        self.assertEqual([call.args[0] for call in table.call_args_list],
                         [fight._Fumbled(self.char1, self.char2, fight.ATTACK,
                                         self.sling, None, True)])

    def test_never_a_row_of_the_close_table(self):
        # PJM110: the table chosen by the body. Face 13 is the close
        # table's *Stumble* and the ranged table's *Damage Weapon*.
        record = self.fumbled(13, dice=(1,))
        self.assertEqual((record.attacker_fumbles, record.fell),
                         ((fight.DAMAGE_WEAPON,), ()))

    def test_the_record_says_it_was_a_shot(self):
        self.assertTrue(self.fumbled(2).shot)

    def test_a_blows_fumble_rolls_the_close_table(self):
        self.sling.delete()
        self.hold(self.char1, "club")
        self.drain(self.char2)
        record = self.shoot(d100=FUMBLED, fumble=(13, 1), how=cw.HOW_BLOW)
        self.assertEqual((record.attacker_fumbles, record.shot), ((fight.STUMBLE,), False))

    def test_the_targets_fumbled_evade_rolls_the_close_table(self):
        record = self.shoot(d100=(80, 99), fumble=(13, 1))
        self.assertEqual((record.defence, record.defender_fumbles),
                         (fight.EVADE, (fight.STUMBLE,)))

    def test_a_creatures_fumble_rolls_its_own_table(self):
        rabbit = self.rabbit()
        with mock.patch("world.fight._fumble_die", side_effect=[13, 1]):
            words, _ = fight._roll_fumble(
                fight._Fumbled(rabbit, self.char1, fight.ATTACK, None))
        self.assertEqual(words, (fight.SPRAWL,))


class TestDisoriented(_ShotFumbles):

    def test_the_next_attack_is_put_off_a_beat(self):
        # PJM114: Disoriented holds nothing.
        self.fumbled(2)
        self.assertEqual(self.char1.ndb.melee_hold_until,
                         START + fight.beat_seconds(self.char1))

    def test_the_pool_is_left_as_the_shot_left_it(self):
        self.fumbled(2)
        self.assertEqual(fight.actions_left(self.char1), fight.pool_size(self.char1) - 1)


class TestDropWeapon(_ShotFumbles):

    def test_the_sling_lies_in_the_room(self):
        record = self.fumbled(5)
        self.assertEqual(record.attacker_fumbles, (fight.DROP_WEAPON,))
        self.assertEqual(self.sling.location, self.room1)
        self.assertNotIn(self.sling, gear.held(self.char1).values())

    def test_a_sling_the_shot_broke_is_rolled_again(self):
        # The shot's own wear (PJ10 (1)) comes first and takes the last use.
        self.sling.condition = 1
        record = self.fumbled(5, 2)
        self.assertEqual(record.attacker_fumbles, (fight.DISORIENTED,))
        self.assertEqual(self.sling.location, self.char1)


class TestSnareWeapon(_ShotFumbles):

    def test_one_d_three_from_the_pool_and_no_hold(self):
        # PJM115: Snare holding a round and not a count of Combat Actions.
        record = self.fumbled(8, 1)
        self.assertEqual(record.attacker_fumbles, (fight.SNARE_WEAPON,))
        self.assertEqual(fight.actions_left(self.char1), 0)
        self.assertIsNone(self.char1.ndb.melee_hold_until)

    def test_never_below_nought(self):
        self.fumbled(8, 3)
        self.assertEqual(fight.actions_left(self.char1), 0)


class TestLoseWeapon(_ShotFumbles):

    def test_the_sling_at_nought_kept_in_the_hand(self):
        # PJM111: Lose Weapon deleting the sling.
        record = self.fumbled(11)
        self.assertEqual(record.attacker_fumbles, (fight.LOSE_WEAPON,))
        self.assertTrue(self.sling.pk)
        self.assertEqual(self.sling.condition, 0)
        self.assertIn(self.sling, gear.held(self.char1).values())
        self.assertFalse(gear.usable(self.sling))

    def test_repair_mends_it(self):
        self.fumbled(11)
        leather = spawn("leather")[0]
        self.addCleanup(lambda: leather.pk and leather.delete())
        leather.location = self.char1
        made = {"result": skillcheck.SUCCESS, "success": True}
        command = CmdRepair()
        command.caller, command.args = self.char1, "sling"
        with mock.patch("commands.repair_commands.skill_check", return_value=made), \
                mock.patch.object(self.char1, "msg"):
            command.func()
        self.assertFalse(leather.pk)
        self.assertEqual(self.sling.condition, 30)
        self.assertTrue(gear.usable(self.sling))


class TestDamageWeapon(_ShotFumbles):

    def test_its_own_dice_ignoring_its_armour_points(self):
        # PJM116: Damage Weapon taking the Armour Points off. The sling's
        # Hit Points are 2 and its Armour Points 1: a 1 is half its
        # condition ignoring them, and nothing past them.
        self.set_stats(self.char1, strength=13, siz=13)         # +1D2, not added
        record = self.fumbled(13, dice=(1,))
        self.assertEqual(record.attacker_fumbles, (fight.DAMAGE_WEAPON,))
        self.assertEqual(self.dice.call_args_list, [mock.call(1, 8)])
        self.assertEqual(self.sling.condition, 100 - 1 - 50)

    def test_its_own_dice_when_a_shield_parried(self):
        self.hold(self.char2, "target_shield", value=DODGE)
        record = self.shoot(d100=(99, 20), fumble=(13,), dice=(1,))
        self.assertEqual((record.defence, record.attacker_fumbles),
                         (fight.PARRY, (fight.DAMAGE_WEAPON,)))
        self.assertEqual(self.dice.call_args_list, [mock.call(1, 8)])

    def test_a_two_breaks_it(self):
        self.fumbled(13, dice=(2,))
        self.assertEqual(self.sling.condition, 0)


class TestHitAlly(_ShotFumbles):

    def test_rolled_again(self):
        # PJM112: the row built as the close table's blow on oneself.
        door = self.door(self.char1)
        record = self.fumbled(15, 2)
        self.assertEqual((record.attacker_fumbles, record.attacker_blows),
                         ((fight.DISORIENTED,), ()))
        door.assert_not_called()

    def test_rolled_again_while_player_against_player_is_open(self):
        with mock.patch.object(haven, "PVP_ENABLED", True):
            record = self.fumbled(16, 2)
        self.assertEqual(record.attacker_fumbles, (fight.DISORIENTED,))


class TestMisfire(_ShotFumbles):

    def test_the_shot_on_the_shooter_through_its_door(self):
        # PJM113: Misfire on the target.
        own, theirs = self.door(self.char1), self.door(self.char2)
        record = self.fumbled(17, CHEST, dice=(4,))
        self.assertEqual(record.attacker_fumbles, (fight.MISFIRE,))
        own.assert_called_once_with(4, location="chest", source=self.char1, made=None,
                                    how=cw.HOW_SHOT, quiet_clock=True)
        theirs.assert_not_called()
        (blow,) = record.attacker_blows
        self.assertEqual((blow.location, blow.rolled, blow.armour, blow.through),
                         ("chest", 4, 0, 4))
        self.assertEqual(self.dice.call_args_list, [mock.call(1, 8)])

    def test_the_damage_modifier_where_the_row_says_so(self):
        self.set_stats(self.char1, strength=13, siz=13)         # +1D2
        record = self.fumbled(17, CHEST, dice=(4, 2))
        self.assertEqual(self.dice.call_args_list, [mock.call(1, 8), mock.call(1, 2)])
        self.assertEqual(record.attacker_blows[0].rolled, 6)

    def test_the_armour_there_is_taken_off(self):
        helm = spawn("bone_helm")[0]
        self.addCleanup(lambda: helm.pk and helm.delete())
        helm.location = self.char1
        self.assertTrue(helm.wear(self.char1, True, quiet=True))   # premise
        armour = gear.armour_at(self.char1, "head")
        record = self.fumbled(17, HEAD, dice=(armour + 1,))
        (blow,) = record.attacker_blows
        self.assertEqual((blow.location, blow.armour, blow.through), ("head", armour, 1))


class TestAMisfireThatKills(ActivityLogMixin, _ShotFumbles):

    def test_the_clock_and_the_death_line(self):
        # No `made`, no Resilience test (OQ-WN1): a vital Major Wound
        # knocks out and starts the clock; the clock kills, and the line
        # reads blood after `character` (OQ-PJ7).
        char = self.char1
        char.db.hero_glancing_off = True
        maximum = wounds.maxima_of(char)["head"]
        char.db.body_damage = {"head": 2 * maximum - 1}
        record = self.fumbled(17, HEAD, dice=(1,))
        outcome = record.attacker_blows[0].outcome
        (wound,) = outcome["wounds"]
        self.assertEqual((outcome["dies"], wound["level"], wound["clock"]),
                         (False, wounds.MAJOR, True))
        deadline = wounds.clocks_of(char)["head"]
        with mock.patch("world.wounds._now", return_value=deadline), \
                mock.patch.object(char, "msg"):
            wounds._clock_due(char, "head", deadline)
        (entry,) = self.activity_records("death")
        self.assertEqual((entry["cause"], entry["after"], "how" in entry),
                         ("blood", "character", False))


class TestTheLines(_ShotFumbles):
    """char3 a stranger in the room; what each reads after the exchange's line."""

    def setUp(self):
        super().setUp()
        self.char3 = create_object(CHARACTER, key="Char3", location=self.room1,
                                   home=self.room1)

    def said(self, record):
        with heard(self.char1, self.char2, self.char3) as seen:
            fight._say(self.char1, self.char2, record, self.room1)
        return {who: seen[who][1:] for who in (self.char1, self.char2)} | {
            self.char3: seen[self.char3]}

    def name(self, body, reader):
        return body.name_in_sentence(reader)

    def sling_to(self, reader):
        return self.sling.get_display_name(reader)

    def test_disoriented_to_the_two(self):
        c1, c2, c3 = self.char1, self.char2, self.char3
        seen = self.said(self.fumbled(2))
        self.assertEqual(seen[c1], ["You lose sight of the mark."])
        self.assertEqual(seen[c2], [f"{cap(self.name(c1, c2))} loses sight of the mark."])
        self.assertEqual(seen[c3], [])

    def test_snare_weapon_to_the_two(self):
        c1, c2, c3 = self.char1, self.char2, self.char3
        seen = self.said(self.fumbled(8, 1))
        self.assertEqual(seen[c1], [f"The {self.sling_to(c1)} tangles in your hand."])
        self.assertEqual(seen[c2], [f"The {self.sling_to(c2)} tangles in "
                                    f"{self.name(c1, c2)}'s hand."])
        self.assertEqual(seen[c3], [])

    def test_lose_weapon_to_the_two_and_no_gives_way(self):
        c1, c2, c3 = self.char1, self.char2, self.char3
        seen = self.said(self.fumbled(11))
        self.assertEqual(seen[c1], [f"The cord of the {self.sling_to(c1)} snaps."])
        self.assertEqual(seen[c2], [f"The cord of the {self.sling_to(c2)} snaps."])
        self.assertEqual(seen[c3], [])

    def test_a_damage_weapon_that_breaks_it_gives_way(self):
        c1 = self.char1
        seen = self.said(self.fumbled(13, dice=(2,)))
        self.assertEqual(seen[c1], [f"The {self.sling_to(c1)} jars hard in your grip.",
                                    f"The {self.sling_to(c1)} cracks and gives way."])

    def test_drop_weapon_to_the_room(self):
        c1, c3 = self.char1, self.char3
        seen = self.said(self.fumbled(5))
        self.assertEqual(seen[c3], [f"{cap(self.name(c1, c3))} loses hold of the "
                                    f"{self.sling_to(c3)}, and it falls to the ground."])

    def test_misfire_to_the_room(self):
        c1, c2, c3 = self.char1, self.char2, self.char3
        seen = self.said(self.fumbled(17, CHEST, dice=(1,)))
        self.assertEqual(seen[c1], ["You catch yourself with the shot."])
        self.assertEqual(seen[c3], [f"{cap(self.name(c1, c3))} catches themselves "
                                    "with the shot."])
        self.assertEqual(len(seen[c2]), 1)

    def test_the_misfire_that_glances(self):
        helm = spawn("bone_helm")[0]
        self.addCleanup(lambda: helm.pk and helm.delete())
        helm.location = self.char1
        self.assertTrue(helm.wear(self.char1, True, quiet=True))   # premise
        seen = self.said(self.fumbled(17, HEAD, dice=(1,)))
        self.assertEqual(seen[self.char1], ["You catch yourself with the shot, "
                                            "but it glances off."])

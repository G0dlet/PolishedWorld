"""
The exchange takes a shot (Projectiles Decomposition PJ-T9; PJ5 (1), (2),
PD1, PJ12, PJD3, PJD13 (1)).

`world.melee.exchange(attacker, defender, how=...)` is told the act by the
door's own word: `blow` when it is not given, `shot` for a shot; any other
word raises before anything is written. A shot is the exchange a blow is,
with PJ5's three differences, and the door is told it was a shot:

- **TestTheSkill** -- the roll is the launcher's ranged style, made a trait
  at the first shot (BD3), and that style is what a hit teaches (ML20); no
  usable launcher shoots nothing and writes nothing; a word the door does
  not know raises with nothing written.
- **TestTheDefence** -- a creature Evades a shot, and one with no Combat
  Action is undefended; a helpless body is helpless, and the shot is
  rolled at it (PJ-T21); a target shield parries, beside a club or alone,
  and stops a shot of its own size whole (core p. 129); a club does not
  parry a shot and its bearer Evades, and Evade's price is written (core
  p. 140, p. 136); a club still parries a blow.
- **TestTheDamageModifier** -- added where the launcher's row says so, and
  not where a planted row does not (core p. 141).
- **TestTheRoad** -- the manoeuvres are asked for a shot (ML4); a fumbled
  shot rolls the Ranged Weapon Fumbles (PJ-T22; its rows are
  tests/test_melee_shot_fumbles.py's), while the defender's fumbled Evade
  rolls its table as before.
- **TestTheDoor** -- the door is handed `shot` for a shot and `blow` for a
  blow (PJ12 (2)); a rabbit shot dead leaves a `slay` line that says `shot`.
- **TestTheWords** -- a shot's line says *shoot* (PJD13 (1)).

A blow resolving as before is held by every other test of the exchange,
which call it without the word.

The dice are patched as in tests/test_melee_exchange.py. char1 holds a sling
in the right hand and carries one sling bullet (PJ-T10: a shot with none is
no shot), its style at 70 and Unarmed at 50, so a d100 of 60 hits
on the sling's style and misses on Unarmed; an 80 misses on both. Red before green: against
`e4e15b3` `exchange` takes no word, and a sling held through the exchange
rolls on Unarmed (`style` None, a miss at 60).

    evennia test --settings settings.py tests.test_melee_shot
"""

from types import MappingProxyType
from unittest import mock

from evennia.prototypes.spawner import spawn

from tests.test_activity_log import ActivityLogMixin
from tests.test_melee_exchange import DODGE, START, _Exchange
from world import creature_wounds as cw
from world import gear, melee, skillcheck

SLING = "style_sling"
AIM = 70            # char1's sling style: a 60 hits, and misses on Unarmed's 50


class _Shot(_Exchange):
    """char1 holds a sling, its style at `AIM`, and carries `BULLETS`."""

    # PJ-T10: a shot with no projectile is no shot, so char1 carries one.
    BULLETS = 1

    def setUp(self):
        super().setUp()
        self.sling = self.launcher(self.char1)
        self.bullets(self.char1, self.BULLETS)

    def bullets(self, char, count, prototype_key="sling_bullet"):
        """Spawn `count` bullets into what `char` carries itself."""
        made = []
        for _ in range(count):
            obj = spawn(prototype_key)[0]
            self.addCleanup(lambda obj=obj: obj.pk and obj.delete())
            obj.location = char
            made.append(obj)
        return made

    def carried(self, char=None):
        """The bullets `char`, char1 when not given, carries itself."""
        return gear.carried_of_kind(char or self.char1, "bullet")

    def launcher(self, char, prototype_key="sling", value=AIM):
        obj = spawn(prototype_key)[0]
        self.addCleanup(lambda: obj.pk and obj.delete())
        obj.location = char
        taken, reason = gear.hold(char, obj, "right")
        self.assertTrue(taken, reason)                          # premise
        if value is not None:
            self.skill(char, melee.shooting_with(char).style, value)
        return obj

    def shoot(self, defender=None, d100=(), dice=(), fumble=(), how=cw.HOW_SHOT):
        """One shot with the dice fixed; the mocks are kept for reading."""
        with mock.patch("world.skillcheck.randint", side_effect=list(d100)) as self.d100, \
                mock.patch("evennia.contrib.rpg.dice.dice.randint",
                           side_effect=list(dice)) as self.dice, \
                mock.patch("world.melee.randint", return_value=12), \
                mock.patch("world.melee._fumble_die", side_effect=list(fumble)) as self.fumble:
            return melee.exchange(self.char1, defender or self.char2, how=how)


class TestTheSkill(_Shot):

    def test_a_shot_rolls_the_launchers_style(self):
        self.drain(self.char2)
        record = self.shoot(d100=(60,), dice=(4,))
        self.assertEqual((record.style, record.weapon, record.defence, record.hit),
                         (SLING, self.sling, melee.NONE, True))

    def test_the_style_is_a_trait_from_the_first_shot(self):
        self.char1.skills.remove(SLING)
        sling = self.sling
        self.assertIsNone(self.char1.skills.get(SLING))         # premise
        self.drain(self.char2)
        record = self.shoot(d100=(97,))
        self.assertIsNotNone(self.char1.skills.get(SLING))
        self.assertEqual((record.style, record.weapon), (SLING, sling))

    def test_a_hit_teaches_the_style(self):
        self.drain(self.char2)
        with mock.patch.object(self.char1, "attempt_skill_improvement",
                               return_value=None) as taught:
            record = self.shoot(d100=(30,), dice=(4,))
        taught.assert_called_once_with(SLING, record.attack)

    def test_no_launcher_shoots_nothing_and_writes_nothing(self):
        self.sling.delete()
        self.hold(self.char1, "club")
        self.assertIsNone(self.shoot())
        self.d100.assert_not_called()
        self.assertEqual(melee.actions_left(self.char1), melee.pool_size(self.char1))
        self.assertIsNone(self.char1.db.fought_at)

    def test_a_word_the_door_does_not_know_writes_nothing(self):
        with self.assertRaises(ValueError):
            self.shoot(how=cw.HOW_WOUNDS)
        self.assertEqual(melee.actions_left(self.char1), melee.pool_size(self.char1))
        self.assertIsNone(self.char1.db.fought_at)


class TestTheDefence(_Shot):

    def test_a_creature_evades(self):
        record = self.shoot(self.rabbit(evade=30), d100=(80, 20))
        self.assertEqual((record.defence, record.winner), (melee.EVADE, skillcheck.DEFENDER))

    def test_a_creature_with_no_combat_action_is_undefended(self):
        rabbit = self.rabbit(evade=30)
        self.drain(rabbit)
        # PJ-T21: 70, -5 for the sling's DEX and -10 for the rabbit's SIZ
        # 4 (core p. 141): a 50 hits at 55.
        record = self.shoot(rabbit, d100=(50,), dice=(1,))
        self.assertEqual((record.defence, record.hit, record.attack["target"]),
                         (melee.NONE, True, 55))

    def test_a_helpless_body(self):
        # PJ-T21 (PJ5 (3)): a helpless body is no automatic critical to a
        # shot, as it is to a blow (HB1); the shot is rolled, at 70, -5 for
        # the sling's DEX and +10 for the helpless target (core p. 141).
        self.char2.db.collapsed = True
        record = self.shoot(d100=(50,), dice=(1,))
        self.assertEqual((record.defence, record.attack["target"], record.hit),
                         (melee.HELPLESS, 75, True))

    def test_a_target_shield_beside_a_club_parries_it_whole(self):
        self.hold(self.char2, "club", value=DODGE)
        shield = self.hold(self.char2, "target_shield", hand="left", value=DODGE)
        record = self.shoot(d100=(30, 20), dice=(5,))
        self.assertEqual((record.defence, record.parry, record.parried, record.through),
                         (melee.PARRY, shield, 5, 0))

    def test_a_target_shield_alone_parries(self):
        shield = self.hold(self.char2, "target_shield", value=DODGE)
        record = self.shoot(d100=(30, 20), dice=(5,))
        self.assertEqual((record.defence, record.parry), (melee.PARRY, shield))

    def test_a_club_does_not_parry_a_shot(self):
        self.hold(self.char2, "club", value=DODGE)
        record = self.shoot(d100=(80, 20))
        self.assertEqual((record.defence, record.parry, record.winner),
                         (melee.EVADE, None, skillcheck.DEFENDER))

    def test_evades_price_is_written(self):
        self.hold(self.char2, "club", value=DODGE)
        self.shoot(d100=(80, 20))
        self.assertEqual(self.char2.ndb.melee_hold_until,
                         START + melee.beat_seconds(self.char2))

    def test_a_club_still_parries_a_blow(self):
        self.sling.delete()
        self.hold(self.char1, "club")
        club = self.hold(self.char2, "club", value=DODGE)
        record = self.shoot(d100=(30, 20), dice=(5,), how=cw.HOW_BLOW)
        self.assertEqual((record.defence, record.parry), (melee.PARRY, club))


def _row_without_modifier(key):
    """`gear.WEAPONS` with `key`'s row planted without its Damage Modifier."""
    rows = dict(gear.WEAPONS)
    row = dict(rows[key])
    row["damage_modifier"] = None
    rows[key] = MappingProxyType(row)
    return MappingProxyType(rows)


class TestTheDamageModifier(_Shot):

    def setUp(self):
        super().setUp()
        self.set_stats(self.char1, strength=13, siz=13)         # 26: +1D2
        self.drain(self.char2)

    def test_added_where_the_row_says_so(self):
        self.assertTrue(gear.weapon(self.sling)["damage_modifier"])   # premise
        record = self.shoot(d100=(30,), dice=(4, 2))
        self.assertEqual(self.dice.call_args_list, [mock.call(1, 8), mock.call(1, 2)])
        self.assertEqual(record.rolled, 6)

    def test_not_where_the_row_does_not(self):
        with mock.patch.object(gear, "WEAPONS", _row_without_modifier("sling")):
            record = self.shoot(d100=(30,), dice=(4,))
        self.assertEqual(self.dice.call_args_list, [mock.call(1, 8)])
        self.assertEqual(record.rolled, 4)


class TestTheRoad(_Shot):

    def test_the_manoeuvres_are_asked(self):
        self.drain(self.char2)
        with mock.patch("world.melee._choose", wraps=melee._choose) as chosen:
            self.shoot(d100=(30,), dice=(4,))
        chosen.assert_called_once()

    def test_a_fumbled_shot_rolls_the_ranged_table(self):
        # PJ-T22: no longer a plain miss (PJD18).
        self.drain(self.char2)
        record = self.shoot(d100=(99,), fumble=(2,))
        self.assertEqual(record.attack["result"], skillcheck.FUMBLE)    # premise
        self.assertEqual((record.hit, record.attacker_fumbles),
                         (False, (melee.DISORIENTED,)))

    def test_the_defenders_fumbled_evade_rolls_as_before(self):
        record = self.shoot(d100=(80, 99), fumble=(2,))
        self.assertEqual(record.defended["result"], skillcheck.FUMBLE)  # premise
        self.assertNotEqual(record.defender_fumbles, ())


class TestTheDoor(_Shot):

    def test_a_shot_is_named_to_the_door(self):
        self.drain(self.char2)
        door = self.door(self.char2)
        self.shoot(d100=(30,), dice=(4,))
        self.assertEqual(door.call_args.kwargs["how"], cw.HOW_SHOT)

    def test_a_blow_is_named_to_the_door(self):
        self.sling.delete()
        self.hold(self.char1, "club")
        self.drain(self.char2)
        door = self.door(self.char2)
        self.strike(d100=(30,), dice=(4,))
        self.assertEqual(door.call_args.kwargs["how"], cw.HOW_BLOW)


class TestTheSlayLine(ActivityLogMixin, _Shot):

    def test_a_rabbit_shot_dead_says_shot(self):
        rabbit = self.rabbit()
        record = self.shoot(rabbit, d100=(30, 50), dice=(6,))
        self.assertTrue(record.outcome["dies"])                  # premise
        (line,) = self.activity_records("slay")
        self.assertEqual(line["how"], "shot")


class TestTheWords(_Shot):

    def test_a_missed_shot_says_shoot(self):
        self.drain(self.char2)
        record = self.shoot(d100=(97,))
        with mock.patch.object(self.room1, "msg_contents") as told:
            melee._say(self.char1, self.char2, record, self.room1)
        said = told.call_args_list[0].args[0]
        self.assertIn("shoot", said)

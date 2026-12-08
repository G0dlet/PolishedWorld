"""
What fells a body (Dangerous Rooms Decomposition §9, DR-T21; DR10 (5),
(6)): the fumble's *Stumble* lays the fumbler down, and a blow whose damage
as rolled is more than the target's SIZ calls for a test of Athletics, lost,
the body falls.

- **TestTheReaders** -- `athletics_value` and `size_value` on both kinds
  of body: a character's skill and characteristic, a creature's fields.
- **TestTheCall** -- one over the SIZ tests and equal does not; the
  defender's SIZ, not the attacker's; the damage as rolled, before the
  parry; the test lost lays the body down for one beat and won keeps it
  standing; its modifier is the body's physical one; it teaches nothing.
- **TestWhoIsNotKnockedDown** -- a creature with no Athletics, a helpless
  target, a blow that kills, a body that already lies, one gone from the
  room, and the fumbler's blow on itself.
- **TestTheWolf** -- a wolf's Athletics is its field.
- **TestStumble** -- the row and its 1D3, no longer rolled again; a
  fumbled attack, parry and Evade lay the fumbler down for 1 + 1D3 beats
  and Combat Actions, and never the other body; a body that lies forfeits
  again in silence; a fumbled parry and a blow that kills lay nothing down.
- **TestTheLines** -- `FELL` to the room after the exchange's own line,
  never from inside the exchange; `fall(..., quiet=True)` says nothing.

char1 strikes char2, SIZ 12 (`_Exchange.set_stats`); the damage is fixed
by patching `_weapon_damage` with no Damage Modifier, and the door is a
mock where the wound would get in the way. Both characters have a pool of
2, a beat of `ROUND_SECONDS / 2`; char2's Athletics is set to 60.

Red before green: against `860f26d`'s code the module fails --
`size_value` and `athletics_value` are missing and *Stumble* is rolled
again. The task's own red, written first: a fumble die on *Stumble*'s row
gave *Falter* on the next face, the row rolled again.

    evennia test --settings settings.py tests.test_melee_knockback
"""

from unittest import mock

from evennia.prototypes.spawner import spawn

from world import melee, skill_base, skillcheck
from world.melee import ROUND_SECONDS, STUMBLE
from tests.test_melee_beat import heard
from tests.test_melee_exchange import DODGE, START
from tests.test_melee_prone import _Prone

D100 = "world.skillcheck.randint"
CHAR_BEAT = ROUND_SECONDS / 2
ATHLETICS = 60
HIT = 30            # char1's attack, under STRIKE (50)
WON = 20            # char2's Athletics test, under 60
LOST = 90           # over it


class _Knock(_Prone):
    """char1 strikes char2 (SIZ 12, Athletics 60); the wolf on demand."""

    def setUp(self):
        super().setUp()
        self.skill(self.char2, "athletics", ATHLETICS)

    def blow(self, rolled, d100, defender=None, door=None, drain=True):
        """One exchange of char1's, the damage `rolled`, the defender's door a mock."""
        defender = defender or self.char2
        if drain:
            self.drain(defender)
        with mock.patch("world.melee._weapon_damage", return_value=rolled), \
                mock.patch("world.melee._damage_modifier", return_value=0), \
                mock.patch.object(defender, "apply_health_damage",
                                  return_value=door) as self.the_door:
            return self.strike(defender=defender, d100=d100)

    def wolf(self):
        wolf = spawn("wolf")[0]
        self.addCleanup(lambda: wolf.pk and wolf.delete())
        wolf.location = self.room1
        return wolf


class TestTheReaders(_Knock):

    def test_a_characters_athletics_is_the_skill(self):
        with mock.patch("world.skill_base.value_of", return_value=44) as skill:
            self.assertEqual(self.char1.athletics_value(), 44)
        skill.assert_called_once_with(self.char1, "athletics")

    def test_a_characters_athletics_without_a_trait_is_its_base(self):
        self.char1.skills.remove("athletics")
        self.assertEqual(self.char1.athletics_value(),
                         skill_base.base_for(self.char1, "athletics"))

    def test_a_characters_size_is_its_siz(self):
        self.assertEqual(self.char2.size_value(), 12)

    def test_a_creatures_are_its_fields(self):
        wolf = self.wolf()
        self.assertEqual((wolf.athletics_value(), wolf.size_value()), (80, 10))
        self.assertEqual((self.target.athletics_value(), self.target.size_value()),
                         (None, 4))


class TestTheCall(_Knock):

    def test_one_over_the_siz_tests_and_lost_the_body_falls(self):
        record = self.blow(13, (HIT, LOST))
        self.assertEqual((record.knockback["result"], record.knockback["target"]),
                         (skillcheck.FAILURE, ATHLETICS))
        self.assertTrue(melee.lies(self.char2))
        self.assertEqual(self.stamp(self.char2), START + CHAR_BEAT)
        self.assertEqual(record.fell, (self.char2,))

    def test_equal_to_the_siz_calls_no_test(self):
        # DRM110: `>=` for `>`.
        record = self.blow(12, (HIT, LOST))
        self.assertEqual((record.knockback, self.d100.call_count), (None, 1))
        self.assertFalse(melee.lies(self.char2))

    def test_the_test_won_keeps_its_feet(self):
        # DRM112: a fall with the test won.
        record = self.blow(13, (HIT, WON))
        self.assertTrue(record.knockback["success"])
        self.assertFalse(melee.lies(self.char2))
        self.assertEqual(record.fell, ())

    def test_the_defenders_siz_and_not_the_attackers(self):
        # DRM111: the attacker's SIZ.
        self.set_stats(self.char1, siz=20)
        record = self.blow(13, (HIT, LOST))
        self.assertIsNotNone(record.knockback)
        self.assertTrue(melee.lies(self.char2))

    def test_the_damage_as_rolled_before_the_parry(self):
        # DRM109: the damage after the parry.
        self.hold(self.char1, "club")
        self.hold(self.char2, "club", value=DODGE)
        record = self.blow(13, (HIT, WON, LOST), drain=False)
        self.assertEqual((record.defence, record.rolled, record.parried, record.through),
                         (melee.PARRY, 13, 13, 0))                # premise
        self.the_door.assert_not_called()
        self.assertFalse(record.knockback["success"])
        self.assertTrue(melee.lies(self.char2))

    def test_its_modifier_is_the_bodys_physical_one(self):
        with mock.patch.object(self.char2, "physical_modifier", return_value=-20):
            record = self.blow(13, (HIT, 55))
        self.assertEqual(record.knockback["target"], ATHLETICS - 20)
        self.assertTrue(melee.lies(self.char2))

    def test_it_teaches_nothing(self):
        with mock.patch.object(self.char2, "attempt_skill_improvement") as taught:
            record = self.blow(13, (HIT, WON))
        self.assertTrue(record.knockback["success"])              # premise
        taught.assert_not_called()

    def test_the_fall_takes_its_combat_action(self):
        with mock.patch.object(melee, "forfeit", wraps=melee.forfeit) as forfeit:
            self.blow(13, (HIT, LOST))
        forfeit.assert_called_once_with(self.char2, 1)


class TestWhoIsNotKnockedDown(_Knock):

    def test_a_creature_with_no_athletics(self):
        record = self.blow(5, (HIT,), defender=self.target)
        self.assertGreater(record.rolled, self.target.size_value())  # premise
        self.assertEqual((record.knockback, self.d100.call_count), (None, 1))
        self.assertFalse(melee.lies(self.target))

    def test_a_helpless_target(self):
        self.char2.db.collapsed = True
        record = self.blow(13, (LOST,), drain=False)
        self.assertEqual(record.defence, melee.HELPLESS)          # premise
        self.assertEqual((record.knockback, self.d100.call_count), (None, 0))
        self.assertFalse(melee.lies(self.char2))

    def test_a_blow_that_kills(self):
        record = self.blow(13, (HIT, LOST), door={"dies": True})
        self.assertEqual((record.knockback, self.d100.call_count), (None, 1))
        self.assertFalse(melee.lies(self.char2))

    def test_a_creature_the_blow_kills_is_not_read(self):
        # The ring's find: a killed creature is deleted, and its SIZ cannot
        # be read after the door (`TestTheDoor`'s rabbit at the first run).
        self.drain(self.target)
        with mock.patch("world.melee._weapon_damage", return_value=30), \
                mock.patch("world.melee._damage_modifier", return_value=0):
            record = self.strike(defender=self.target, d100=(HIT,))
        self.assertTrue(record.outcome["dies"])                     # premise
        self.assertFalse(self.target.pk)                            # premise
        self.assertEqual((record.knockback, record.fell), (None, ()))

    def test_a_body_that_lies_has_nothing_to_fall_from(self):
        melee.fall(self.char2)
        until = self.stamp(self.char2)
        record = self.blow(13, (HIT, LOST))
        self.assertEqual((record.knockback, self.d100.call_count, record.fell),
                         (None, 1, ()))
        self.assertEqual(self.stamp(self.char2), until)

    def test_a_body_gone_from_the_room(self):
        def moved(*args, **kwargs):
            self.char2.location = self.room2
        self.drain(self.char2)
        with mock.patch("world.melee._weapon_damage", return_value=13), \
                mock.patch("world.melee._damage_modifier", return_value=0), \
                mock.patch.object(self.char2, "apply_health_damage", side_effect=moved):
            record = self.strike(d100=(HIT, LOST))
        self.assertEqual((record.knockback, self.d100.call_count), (None, 1))
        self.assertFalse(melee.lies(self.char2))

    def test_not_for_a_blow_on_oneself(self):
        self.drain(self.char2)
        with mock.patch("world.melee._weapon_damage", return_value=30), \
                mock.patch("world.melee._damage_modifier", return_value=0), \
                mock.patch.object(self.char1, "apply_health_damage", return_value=None):
            record = self.strike(d100=(99,), fumble=(17, 20))
        self.assertEqual(record.attacker_fumbles, (melee.HIT_ALLY,))   # premise
        self.assertEqual(record.attacker_blows[0].rolled, 30)          # premise
        self.assertEqual((record.knockback, self.d100.call_count), (None, 1))
        self.assertFalse(melee.lies(self.char1))


class TestTheWolf(_Knock):

    def setUp(self):
        super().setUp()
        self.beast = self.wolf()

    def test_its_athletics_lost_it_falls(self):
        record = self.blow(11, (HIT, 85), defender=self.beast)
        self.assertEqual(record.knockback["target"], 80)
        self.assertTrue(melee.lies(self.beast))

    def test_its_athletics_won_it_stands(self):
        record = self.blow(11, (HIT, 50), defender=self.beast)
        self.assertTrue(record.knockback["success"])
        self.assertFalse(melee.lies(self.beast))

    def test_its_siz_is_ten(self):
        self.assertIsNone(self.blow(10, (HIT, 85), defender=self.beast).knockback)


class TestStumble(_Knock):

    def roll(self, *faces):
        """One fumble of char1's on the table, the faces given."""
        with mock.patch("world.melee._fumble_die", side_effect=list(faces)) as self.die:
            return melee._roll_fumble(melee._Fumbled(
                self.char1, self.char2, melee.ATTACK, None))

    def test_the_row_and_its_die(self):
        # The task's red: the row rolled again gave Falter on the 2.
        self.assertEqual(self.roll(13, 2), ((STUMBLE,), (2,)))
        self.assertEqual(self.die.call_count, 2)

    def test_both_faces(self):
        self.assertEqual(self.roll(14, 3), ((STUMBLE,), (3,)))

    def test_a_fumbled_attack_lays_the_fumbler_down(self):
        # DRM113: Stumble felling the other body.
        self.drain(self.char2)
        record = self.strike(d100=(99,), fumble=(13, 2))
        self.assertEqual(record.attacker_fumbles, (STUMBLE,))
        self.assertTrue(melee.lies(self.char1))
        self.assertFalse(melee.lies(self.char2))
        self.assertEqual(self.stamp(self.char1), START + 3 * CHAR_BEAT)
        self.assertEqual(melee.actions_left(self.char1), 0)
        self.assertEqual(record.fell, (self.char1,))

    def test_a_fumbled_parry_lays_the_defender_down(self):
        self.hold(self.char2, "club", value=DODGE)
        with mock.patch("world.melee._weapon_damage", return_value=3), \
                mock.patch("world.melee._damage_modifier", return_value=0), \
                mock.patch.object(self.char2, "apply_health_damage", return_value=None):
            record = self.strike(d100=(HIT, 99), fumble=(14, 1))
        self.assertEqual((record.defence, record.defender_fumbles),
                         (melee.PARRY, (STUMBLE,)))                 # premise
        self.assertTrue(melee.lies(self.char2))
        self.assertFalse(melee.lies(self.char1))
        self.assertEqual(self.stamp(self.char2), START + 2 * CHAR_BEAT)
        self.assertEqual(record.fell, (self.char2,))

    def test_a_fumbled_evade_lays_the_defender_down(self):
        with mock.patch("world.melee._weapon_damage", return_value=3), \
                mock.patch("world.melee._damage_modifier", return_value=0), \
                mock.patch.object(self.char2, "apply_health_damage", return_value=None):
            record = self.strike(d100=(HIT, 99), fumble=(13, 3))
        self.assertEqual((record.defence, record.defender_fumbles),
                         (melee.EVADE, (STUMBLE,)))                 # premise
        self.assertTrue(melee.lies(self.char2))
        self.assertEqual(self.stamp(self.char2), START + 4 * CHAR_BEAT)

    def test_a_body_that_lies_forfeits_again_in_silence(self):
        melee.fall(self.char1)
        self.drain(self.char2)
        with mock.patch.object(melee, "forfeit", wraps=melee.forfeit) as forfeit:
            record = self.strike(d100=(99,), fumble=(13, 2))
        forfeit.assert_called_once_with(self.char1, 3)
        self.assertEqual(record.fell, ())
        self.assertEqual(self.stamp(self.char1), START + 3 * CHAR_BEAT)

    def test_a_fumbled_parry_and_a_blow_that_kills_lay_nothing_down(self):
        self.hold(self.char2, "club", value=DODGE)
        with mock.patch("world.melee._weapon_damage", return_value=3), \
                mock.patch("world.melee._damage_modifier", return_value=0), \
                mock.patch.object(self.char2, "apply_health_damage",
                                  return_value={"dies": True}):
            record = self.strike(d100=(HIT, 99), fumble=(13, 1))
        self.assertEqual(record.defender_fumbles, (STUMBLE,))       # premise
        self.assertFalse(melee.lies(self.char2))
        self.assertEqual(record.fell, ())


class TestTheLines(_Knock):

    def test_the_fall_after_the_exchanges_line_to_the_room(self):
        with heard(self.char1, self.char2) as seen:
            record = self.blow(13, (HIT, LOST))
            self.assertEqual(seen, {self.char1: [], self.char2: []})   # none from inside
            melee._say(self.char1, self.char2, record, self.room1)
        self.assertIn("goes home", seen[self.char1][0])
        self.assertTrue(seen[self.char1][1].endswith(" goes down."), seen[self.char1])
        self.assertEqual(seen[self.char2][1], "You go down.")
        self.assertNotIn("goes down", " ".join(seen[self.char1][2:]))   # once

    def test_no_line_for_the_test_won(self):
        with heard(self.char1, self.char2) as seen:
            record = self.blow(13, (HIT, WON))
            melee._say(self.char1, self.char2, record, self.room1)
        self.assertEqual(len(seen[self.char2]), 1)
        self.assertNotIn("down", seen[self.char2][0])

    def test_stumble_says_the_fall_and_nothing_of_its_own(self):
        self.drain(self.char2)
        with heard(self.char1, self.char2) as seen:
            record = self.strike(d100=(99,), fumble=(13, 1))
            melee._say(self.char1, self.char2, record, self.room1)
        self.assertIn("miss", seen[self.char1][0])
        self.assertEqual(seen[self.char1][1:], ["You go down."])

    def test_a_quiet_fall_says_nothing(self):
        with heard(self.char1, self.char2) as seen:
            melee.fall(self.char2, quiet=True)
        self.assertEqual(seen, {self.char1: [], self.char2: []})
        self.assertTrue(melee.lies(self.char2))

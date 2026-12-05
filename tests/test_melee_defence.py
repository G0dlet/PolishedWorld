"""
The automatic defence, Evade's price and the setting (Close Combat
Decomposition ML-T17; CT5, ML1, ML12, MLD7).

- **TestTheLargest** -- the larger of the style's main item and its second
  hand parries, a shield beside a club or a knife (DRD11); the main one at
  the same size; an item outside the style does not count (MLD6).
- **TestTheSizes** -- two sizes or more under the attacking weapon is an
  Evade, one under is a parry that stops half (core pp. 129, 136); empty
  hands and a creature Evade (ML1).
- **TestTheMiss** -- a parry against a miss still spends its Combat Action
  (p. 128: a parry declared ahead *cannot be converted back*; p. 129's
  choice to withhold it is a player's).
- **TestEvadesPrice** -- an Evade won or lost puts the defender's next
  attack off one of its beats; the attacker is not held; a later hold
  stands; a parry holds nobody (p. 136, MLD7).
- **TestTheSetting** -- `tactics_of`: guarded when the word is missing or
  not a setting's word.
- **TestTheBeat** -- guarded at 2 Combat Actions strikes a passive target
  every beat; one spent on a parry costs a beat, in silence; aggressive
  strikes at one; guarded at a pool of one strikes when it is full; the
  first blow is guarded too.

A player's defence has no caller in play before DR (§12 of the
decomposition), so these tests are what holds it.

The exchange's dice are patched as in tests/test_melee_exchange.py; in the
beat's tests the exchange is replaced by one that spends the attacker's
Combat Action, as the real one does, so the pool moves as in a fight.
Red before green: against `55c4a4a` a shield beside a club does not parry,
a knife parries a shield's blow, no hold is written, and the beat strikes
at one Combat Action; `_parry_with`, `tactics_of` and the setting's words
do not exist. Against `13c1966` (DR-T7) a knife beside a shield parries
with the knife.

    evennia test --settings settings.py tests.test_melee_defence
"""

from unittest import mock

from evennia.prototypes.spawner import spawn

from world import melee, skillcheck
from tests.test_melee_beat import DIE, EXCHANGE, _Beat, _record, heard
from tests.test_melee_exchange import DODGE, START, _Exchange


class TestTheLargest(_Exchange):

    def test_a_shield_beside_a_club_parries(self):
        self.hold(self.char1, "club")
        self.hold(self.char2, "club", value=DODGE)
        shield = self.hold(self.char2, "target_shield", hand="left", value=DODGE)
        record = self.strike(d100=(30, 20), dice=(5,))
        self.assertEqual((record.defence, record.parry, record.parried), (melee.PARRY, shield, 5))

    def test_the_main_one_at_the_same_size(self):
        first, second = spawn("club", "club")
        self.addCleanup(lambda: first.pk and first.delete())
        self.addCleanup(lambda: second.pk and second.delete())
        held = melee.FightingWith("bludgeon_shield", first, second, ())
        self.assertIs(melee._parry_with(held, None), first)

    def test_a_knife_beside_a_shield_parries_with_the_shield(self):
        self.hold(self.char1, "club")
        self.hold(self.char2, "stone_knife", value=DODGE)
        shield = self.hold(self.char2, "target_shield", hand="left", value=DODGE)
        record = self.strike(d100=(30, 20), dice=(5,))
        self.assertEqual((record.defence, record.parry, record.parried), (melee.PARRY, shield, 5))

    def test_a_spear_outside_the_style_does_not_parry(self):
        # The knife is the main weapon, right before left; the spear, larger,
        # is held outside *Knife* and does not count (MLD6).
        self.hold(self.char1, "club")
        knife = self.hold(self.char2, "stone_knife", value=DODGE)
        self.hold(self.char2, "spear", hand="left", value=DODGE)
        record = self.strike(d100=(30, 20), dice=(5,))
        self.assertEqual((record.defence, record.parry), (melee.PARRY, knife))


class TestTheSizes(_Exchange):

    def test_a_knife_evades_a_shields_blow(self):
        self.hold(self.char1, "target_shield")
        self.hold(self.char2, "stone_knife", value=DODGE)
        record = self.strike(d100=(60, 30))
        self.assertEqual((record.defence, record.parry, record.winner),
                         (melee.EVADE, None, skillcheck.DEFENDER))

    def test_a_knife_parries_a_club_for_half(self):
        self.hold(self.char1, "club")
        knife = self.hold(self.char2, "stone_knife", value=DODGE)
        record = self.strike(d100=(30, 20), dice=(5,))
        self.assertEqual((record.defence, record.parry, record.parried, record.through),
                         (melee.PARRY, knife, 3, 2))

    def test_empty_hands_evade(self):
        self.hold(self.char1, "club")
        record = self.strike(d100=(60, 30))
        self.assertEqual((record.defence, record.parry), (melee.EVADE, None))

    def test_a_creature_evades(self):
        self.hold(self.char1, "club")
        record = self.strike(self.rabbit(evade=30), d100=(60, 20))
        self.assertEqual(record.defence, melee.EVADE)


class TestTheMiss(_Exchange):

    def test_a_parry_against_a_miss_spends_one(self):
        self.hold(self.char1, "club")
        self.hold(self.char2, "club", value=DODGE)
        record = self.strike(d100=(60, 20))
        self.assertEqual((record.defence, record.hit), (melee.PARRY, False))
        self.assertEqual(melee.actions_left(self.char2), melee.pool_size(self.char2) - 1)


class TestEvadesPrice(_Exchange):
    def setUp(self):
        super().setUp()
        self.hold(self.char1, "club")

    def test_an_evade_won_holds_the_defender_a_beat(self):
        record = self.strike(d100=(60, 30))
        self.assertEqual((record.defence, record.winner), (melee.EVADE, skillcheck.DEFENDER))
        self.assertEqual(self.char2.ndb.melee_hold_until,
                         START + melee.beat_seconds(self.char2))

    def test_an_evade_lost_holds_the_defender_a_beat(self):
        record = self.strike(d100=(30, 60), dice=(1,))
        self.assertEqual((record.defence, record.winner), (melee.EVADE, skillcheck.ATTACKER))
        self.assertEqual(self.char2.ndb.melee_hold_until,
                         START + melee.beat_seconds(self.char2))

    def test_the_attacker_is_not_held(self):
        self.strike(d100=(60, 30))
        self.assertIsNone(self.char1.ndb.melee_hold_until)

    def test_a_later_hold_stands(self):
        self.char2.ndb.melee_hold_until = START + 10.0
        self.strike(d100=(60, 30))
        self.assertEqual(self.char2.ndb.melee_hold_until, START + 10.0)

    def test_a_parry_holds_nobody(self):
        self.hold(self.char2, "club", value=DODGE)
        record = self.strike(d100=(60, 20))
        self.assertEqual(record.defence, melee.PARRY)
        self.assertIsNone(self.char2.ndb.melee_hold_until)


class TestTheSetting(_Exchange):

    def test_guarded_when_the_word_is_missing(self):
        self.assertEqual(melee.tactics_of(self.char1), melee.GUARDED)

    def test_aggressive_when_set(self):
        self.char1.db.tactics = melee.AGGRESSIVE
        self.assertEqual(melee.tactics_of(self.char1), melee.AGGRESSIVE)

    def test_guarded_for_another_word(self):
        self.char1.db.tactics = "berserk"
        self.assertEqual(melee.tactics_of(self.char1), melee.GUARDED)


def _spending(attacker, defender):
    """The exchange's stand-in: it spends the attacker's one, as the real does."""
    melee.spend(attacker)
    return _record()


class TestTheBeat(_Beat):

    def beats(self, marker, count):
        """`count` beats a beat apart; how many of them struck."""
        struck = []
        with mock.patch(EXCHANGE, side_effect=_spending) as exchange, \
                mock.patch(DIE, return_value=1):
            for _ in range(count):
                before = exchange.call_count
                melee._beat(self.char1, marker)
                struck.append(exchange.call_count - before)
                self.now += melee.beat_seconds(self.char1)
        return struck

    def test_guarded_at_two_strikes_a_passive_target_every_beat(self):
        self.assertEqual(melee.pool_size(self.char1), 2)                  # premise
        marker = self.begin()
        self.assertEqual(self.beats(marker, 4), [1, 1, 1, 1])

    def test_one_spent_on_a_parry_costs_a_beat_in_silence(self):
        marker = self.begin()
        self.assertEqual(self.beats(marker, 1), [1])
        self.now -= melee.beat_seconds(self.char1)
        melee.spend(self.char1)                                           # a parry
        self.now += melee.beat_seconds(self.char1)
        self.delay.reset_mock()
        with heard(self.char1, self.char2) as seen:
            struck = self.beats(marker, 1)
        self.assertEqual(struck, [0])
        self.assertEqual((seen[self.char1], seen[self.char2]), ([], []))
        self.delay.assert_called_once_with(
            melee.beat_seconds(self.char1), melee._beat, self.char1, marker)
        self.assertEqual(self.beats(marker, 1), [1])

    def test_aggressive_strikes_at_one(self):
        self.char1.db.tactics = melee.AGGRESSIVE
        marker = self.begin()
        melee.spend(self.char1)
        self.assertEqual(melee.actions_left(self.char1), 1)                # premise
        self.assertEqual(self.beats(marker, 1), [1])

    def test_guarded_at_a_pool_of_one_strikes_when_full(self):
        with mock.patch.object(self.char1, "combat_actions_max", return_value=1):
            marker = self.begin()
            self.assertEqual(self.beats(marker, 3), [1, 1, 1])

    def test_the_first_blow_is_guarded_too(self):
        marker = self.begin()
        melee.spend(self.char1)                                           # a parry
        self.assertEqual(self.beats(marker, 1), [0])

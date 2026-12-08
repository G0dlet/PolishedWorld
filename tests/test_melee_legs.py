"""
tests/test_melee_legs.py

A character's leg (Dangerous Rooms Decomposition §9, DR-T24; Combat Design
DR11 (4), ML14, ML15; closes OQ-ML1 in code; core pp. 145-146): a leg made
useless by a Serious Wound, or that takes a Major Wound, fells the body,
and a useless or maimed leg is -20 % to every physical test.

- **TestTheFall** -- char1 strikes char2's leg through her own door: a
  Serious Wound lost fells her for one beat, on either leg, and resisted
  leaves her standing; a Major Wound fells her whatever the test, and one
  that knocks her out is no fall (a senseless body is helpless); an arm's
  Serious Wound lost fells no one (GR22 already takes the hand); a Major
  Wound on one's own leg from *Hit Ally* fells the fumbler.
- **TestTheLines** -- `FELL` to the room after the blow's line, once.
- **TestTheTerm** -- `physical_modifier`: a useless, a maimed and a severed
  leg each -20; two legs -40; a leg beside a maimed chest -40; an arm
  nothing; the leg's use given back takes the term away.
- **TestTheWalk** -- a body with a useless leg walks (ML14 stands), and a
  felled one walks once it has got up.

char2 has SIZ 12, CON 10 and so legs of 5 Hit Points (`_Exchange`); her
Resilience is set to 60, so the attack's 30 is beaten by a 40 and not by a
98. The damage is fixed by patching `_weapon_damage` with no Damage
Modifier, and stays under her SIZ, so no *Knockback* is called. The
Serious Wound's own 1D3 is the wound's die at 1. *Glancing Blow* is off.

Red before green: against `223485e`'s code the fall and the term are
missing. The task's own red is `physical_modifier` with a useless leg.

    evennia test --settings settings.py tests.test_melee_legs
"""

from unittest import mock

from world import melee, wounds
from world.melee import ROUND_SECONDS
from tests.test_melee_beat import heard
from tests.test_melee_exchange import RIGHT_ARM, START, _Exchange
from tests.test_melee_prone import _Prone

WOUND_DIE = "world.melee._wound_die"
CHAR_BEAT = ROUND_SECONDS / 2
RIGHT_LEG = 3       # 1D20 1-3 (p. 145)
LEFT_LEG = 6        # 4-6
HIT_ALLY = 17       # the fumble die's face for *Hit Ally*
RESILIENCE = 60
HIT = 30            # char1's attack, under STRIKE (50)
RESISTED = 40       # char2's Resilience, over 30 and under 60
LOST = 98           # a failure, and no fumble


class _Legs(_Prone):
    """char1 strikes char2; her door is her own."""

    def setUp(self):
        super().setUp()
        self.skill(self.char2, "resilience", RESILIENCE)
        for char in (self.char1, self.char2):
            char.db.hero_glancing_off = True
        self.leg = wounds.maxima_of(self.char2)["left_leg"]

    def blow(self, damage, resilience, where=LEFT_LEG):
        """One exchange of char1's on a drained char2, the damage `damage`."""
        self.drain(self.char2)
        with mock.patch("world.melee._weapon_damage", return_value=damage), \
                mock.patch("world.melee._damage_modifier", return_value=0), \
                mock.patch(WOUND_DIE, return_value=1):
            return self.strike(d100=(HIT, resilience), where=where)

    def wound(self, record):
        (wound,) = record.outcome["wounds"]
        return wound


class TestTheFall(_Legs):

    def test_a_serious_wound_lost_fells_for_one_beat(self):
        record = self.blow(self.leg, LOST)
        wound = self.wound(record)
        self.assertEqual((wound["level"], wound["state"]),
                         (wounds.SERIOUS, wounds.DISABLED))           # premise
        self.assertEqual(record.fell, (self.char2,))
        self.assertTrue(melee.lies(self.char2))
        self.assertEqual(self.stamp(self.char2), START + CHAR_BEAT)

    def test_the_right_leg_too(self):
        record = self.blow(self.leg, LOST, where=RIGHT_LEG)
        self.assertEqual(self.wound(record)["location"], "right_leg")  # premise
        self.assertEqual(record.fell, (self.char2,))

    def test_a_serious_wound_resisted_stands(self):
        # DRM129: a fall for a Serious Wound whatever the test.
        record = self.blow(self.leg, RESISTED)
        wound = self.wound(record)
        self.assertEqual((wound["level"], wound["state"]), (wounds.SERIOUS, None))
        self.assertEqual(record.fell, ())
        self.assertFalse(melee.lies(self.char2))

    def test_a_major_wound_fells_whatever_the_test(self):
        record = self.blow(2 * self.leg, RESISTED)
        wound = self.wound(record)
        self.assertEqual((wound["level"], wound["unconscious"]), (wounds.MAJOR, False))
        self.assertEqual(record.fell, (self.char2,))
        self.assertTrue(melee.lies(self.char2))

    def test_a_major_wound_that_knocks_out_is_no_fall(self):
        record = self.blow(2 * self.leg, LOST)
        self.assertTrue(self.wound(record)["unconscious"])               # premise
        self.assertTrue(self.char2.is_helpless())
        self.assertEqual(record.fell, ())

    def test_an_arms_serious_wound_lost_fells_no_one(self):
        # DRM127: an arm's wound read as a leg's.
        arm = wounds.maxima_of(self.char2)["right_arm"]
        record = self.blow(arm, LOST, where=RIGHT_ARM)
        self.assertEqual(self.wound(record)["state"], wounds.DISABLED)   # premise
        self.assertEqual(record.fell, ())
        self.assertFalse(melee.lies(self.char2))

    def test_a_major_wound_on_ones_own_leg_fells_the_fumbler(self):
        maximum = wounds.maxima_of(self.char1)["left_leg"]
        self.char1.db.body_damage = {"left_leg": 2 * maximum - 1}
        self.drain(self.char2)
        record = self.strike(d100=(99,), fumble=(HIT_ALLY, LEFT_LEG), dice=(1,))
        (wound,) = record.attacker_blows[0].outcome["wounds"]
        self.assertEqual(wound["level"], wounds.MAJOR)                   # premise
        self.assertEqual(record.fell, (self.char1,))
        self.assertTrue(melee.lies(self.char1))
        self.assertFalse(melee.lies(self.char2))


class TestTheLines(_Legs):

    def test_the_fall_after_the_blows_line(self):
        with heard(self.char1, self.char2) as seen:
            record = self.blow(self.leg, LOST)
            # Her door's push is an empty text; no line is said from inside.
            self.assertEqual(seen, {self.char1: [], self.char2: [""]})
            melee._say(self.char1, self.char2, record, self.room1)
        theirs, hers = seen[self.char1], [line for line in seen[self.char2] if line]
        self.assertIn("goes deep", hers[0])
        self.assertEqual(hers[1:], ["You go down."])
        self.assertIn("goes deep", theirs[0])
        self.assertEqual(sum(line.endswith(" goes down.") for line in theirs), 1, theirs)


class TestTheTerm(_Exchange):

    def states(self, **states):
        self.char1.db.wound_states = states

    def test_a_useless_leg_is_minus_twenty(self):
        self.states(left_leg=wounds.DISABLED)
        self.assertEqual(self.char1.physical_modifier(), -20)

    def test_a_maimed_leg_is_minus_twenty(self):
        self.states(right_leg=wounds.MAIMED)
        self.assertEqual(self.char1.physical_modifier(), -20)

    def test_a_severed_leg_is_minus_twenty(self):
        self.states(left_leg=wounds.SEVERED)
        self.assertEqual(self.char1.physical_modifier(), -20)

    def test_two_legs_are_minus_forty(self):
        # DRM128: the term once for two legs.
        self.states(left_leg=wounds.DISABLED, right_leg=wounds.MAIMED)
        self.assertEqual(self.char1.physical_modifier(), -40)

    def test_a_leg_and_a_maimed_chest_are_minus_forty(self):
        self.states(chest=wounds.MAIMED, left_leg=wounds.DISABLED)
        self.assertEqual(self.char1.physical_modifier(), -40)

    def test_an_arm_is_nothing(self):
        self.states(left_arm=wounds.DISABLED, right_arm=wounds.MAIMED)
        self.assertEqual(self.char1.physical_modifier(), 0)

    def test_the_legs_use_given_back_takes_it_away(self):
        self.states(left_leg=wounds.DISABLED)
        self.assertEqual(self.char1.physical_modifier(), -20)            # premise
        wounds.restore_use(self.char1, "left_leg")
        self.assertEqual(self.char1.physical_modifier(), 0)


class TestTheWalk(_Legs):

    def test_a_useless_leg_walks(self):
        # DRM130: the walk refused.
        self.char2.db.wound_states = {"left_leg": wounds.DISABLED}
        self.exit.at_traverse(self.char2, self.room2)
        self.assertEqual(self.char2.location, self.room2)

    def test_felled_it_walks_once_it_has_got_up(self):
        self.blow(self.leg, LOST)
        self.now = START + CHAR_BEAT
        self.exit.at_traverse(self.char2, self.room2)
        self.assertEqual(self.char2.location, self.room2)

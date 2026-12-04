"""
The wound word (Close Combat Decomposition ML-T6; Combat Design ML16, MLD10).

A stranger's short description says *senseless*, *bleeding*, *maimed* or
*wounded*, the heavier first, from three readers that only read: a wound's
unconsciousness (`wounds.lies_senseless`), a running clock and a stored
state. The bare wound level is never read. Each class names what it
pressures:

- **TestTheReader** -- `wounds.lies_senseless` beside `wounds.unconscious`:
  the same answer while nobody is to be woken, and a time that has passed
  left for `unconscious`, the one reader that wakes.
- **TestTheWord** -- each word, and the order as a chain from all four
  down to one; a blow through the writer reads *senseless*; a starved
  body, every location at a Serious Wound and none of the three, shows
  nothing (WN5); a look at a body whose time has passed wakes no one; a
  wound's word comes before *haggard*; the search finds the body by it.
- **TestTheVocabulary** -- the four words heavier first and first of the
  state words, and no wound word is dropped within `MAX_LENGTH` in any
  combination of the vocabulary.

`world.wounds._now` is patched to a fixed now and `world.wounds.delay` so
no alarm is set; `world.timed_actions.delay` so a knock-out's interrupt
schedules nothing. Every state but the blow's is put on by hand: the
writer's own paths are WN's tests'.

Red before green: against `093d221` the reader and the words do not exist;
fourteen red, and three green both ways -- the unhurt body, the starved
body and the look that wakes no one.

    evennia test --settings settings.py tests.test_melee_wound_word
"""

import itertools
from unittest import mock

from evennia.utils.test_resources import EvenniaTest

from tests.names_fixture import describe
from tests.test_names_sdesc import GARMENT_WORDS, SIZES, _appear
from tests.test_wound_states import LOSE, MADE, ROLL
from world import hero_points, wounds
from world import sdesc as sdesc_rules
from world.body import LOCATIONS
from world.sdesc import compose_text

CHARACTER = "typeclasses.characters.Character"
NOW = 1_000_000.0
UNHURT = "a lean, grey-eyed woman"


def _shown(word):
    return f"a {word}, lean, grey-eyed woman"


class _Wounded(EvenniaTest):
    """char1 a Fresh grey-eyed woman of SIZ 11 (*lean*); char2 looks and searches."""

    character_typeclass = CHARACTER

    def setUp(self):
        super().setUp()
        describe(self.char1, self.char2)
        self.char1.stats.siz.base = 11
        self.char1.traits.fatigue.current = 100
        self.char1.db.respawn_location = self.room2
        # Glancing Blow off: a body with Hero Points has its blow trimmed (HE1).
        hero_points.set_glancing(self.char1, False)
        _appear(self.char1)
        clock = mock.patch("world.wounds._now", return_value=NOW)
        alarm = mock.patch("world.wounds.delay")
        slot = mock.patch("world.timed_actions.delay")
        for patcher in (clock, alarm, slot):
            patcher.start()
            self.addCleanup(patcher.stop)

    def read(self):
        self.char1.sdesc.forget()
        return self.char1.sdesc.get()

    def out(self, seconds):
        """A wound's unconsciousness ending NOW + seconds, by hand."""
        self.char1.db.wound_unconscious = {"location": "head", "until": NOW + seconds}

    def stored(self):
        return self.char1.attributes.has("wound_unconscious")


class TestTheReader(_Wounded):
    def test_before_the_time_it_is_true_as_unconscious_is(self):
        self.out(60)
        self.assertTrue(wounds.lies_senseless(self.char1))
        self.assertTrue(wounds.unconscious(self.char1))

    def test_after_the_time_it_is_false_and_wakes_no_one(self):
        self.out(-1)
        with mock.patch.object(self.char1, "msg") as mine:
            self.assertFalse(wounds.lies_senseless(self.char1))
        self.assertTrue(self.stored())
        mine.assert_not_called()
        # unconscious is the reader that wakes.
        self.assertFalse(wounds.unconscious(self.char1))
        self.assertFalse(self.stored())

    def test_after_the_time_a_clock_due_keeps_it_true(self):
        self.out(-1)
        self.char1.db.wound_clocks = {"chest": NOW - 1}
        self.assertTrue(wounds.lies_senseless(self.char1))
        self.assertTrue(wounds.unconscious(self.char1))
        self.assertTrue(self.stored())

    def test_a_running_clock_without_a_record_is_false(self):
        self.char1.db.wound_clocks = {"left_leg": NOW + 600}
        self.assertFalse(wounds.lies_senseless(self.char1))

    def test_no_record_is_false(self):
        self.assertFalse(wounds.lies_senseless(self.char1))
        self.assertFalse(wounds.unconscious(self.char1))


class TestTheWord(_Wounded):
    def test_an_unhurt_body_has_no_word(self):
        self.assertEqual(self.read(), UNHURT)

    def test_a_blow_that_knocks_out_reads_senseless(self):
        with mock.patch(ROLL, return_value=LOSE):
            self.char1.apply_health_damage(5, location="head", made=MADE)
        self.assertTrue(self.stored())
        self.assertEqual(self.read(), _shown("senseless"))

    def test_a_running_clock_reads_bleeding(self):
        self.char1.db.wound_clocks = {"left_leg": NOW + 600}
        self.assertEqual(self.read(), _shown("bleeding"))

    def test_a_maimed_or_severed_location_reads_maimed(self):
        for state in (wounds.MAIMED, wounds.SEVERED):
            with self.subTest(state=state):
                self.char1.db.wound_states = {"right_arm": state}
                self.assertEqual(self.read(), _shown("maimed"))

    def test_a_disabled_limb_reads_wounded(self):
        for location in ("right_arm", "left_leg"):
            with self.subTest(location=location):
                self.char1.db.wound_states = {location: wounds.DISABLED}
                self.assertEqual(self.read(), _shown("wounded"))

    def test_the_heavier_first(self):
        self.out(60)
        self.char1.db.wound_clocks = {"left_leg": NOW + 600}
        self.char1.db.wound_states = {"left_leg": wounds.MAIMED, "right_arm": wounds.DISABLED}
        self.assertEqual(self.read(), _shown("senseless"))
        self.char1.attributes.remove("wound_unconscious")
        self.assertEqual(self.read(), _shown("bleeding"))
        self.char1.attributes.remove("wound_clocks")
        self.assertEqual(self.read(), _shown("maimed"))
        self.char1.db.wound_states = {"right_arm": wounds.DISABLED}
        self.assertEqual(self.read(), _shown("wounded"))

    def test_a_starved_body_shows_nothing(self):
        maxima = wounds.maxima_of(self.char1)
        self.char1.apply_health_damage(max(maxima.values()), location=wounds.ALL)
        damages = wounds.damage_of(self.char1)
        self.assertEqual({wounds.level(maxima[key], damages.get(key, 0)) for key in LOCATIONS},
                         {wounds.SERIOUS})   # receipt: every location at a Serious Wound
        self.assertEqual(wounds.states_of(self.char1), {})
        self.assertEqual(wounds.clocks_of(self.char1), {})
        self.assertFalse(self.stored())
        self.assertEqual(self.read(), UNHURT)

    def test_a_look_wakes_no_one(self):
        self.out(-1)
        with mock.patch.object(self.char1, "msg") as mine, \
                mock.patch.object(self.char2, "msg") as theirs:
            self.assertEqual(self.read(), UNHURT)
        self.assertTrue(self.stored())
        mine.assert_not_called()
        theirs.assert_not_called()

    def test_a_wound_word_comes_before_haggard(self):
        self.char1.traits.fatigue.current = 10
        self.char1.db.wound_states = {"right_arm": wounds.DISABLED}
        self.assertEqual(self.read(), _shown("wounded"))

    def test_the_search_finds_the_body_by_its_word(self):
        self.out(60)
        self.char1.sdesc.forget()
        self.assertEqual(list(self.char2.search("senseless", quiet=True)), [self.char1])
        self.char1.attributes.remove("wound_unconscious")
        self.char1.sdesc.forget()
        self.assertEqual(self.char2.search("senseless", quiet=True), [])


class TestTheVocabulary(EvenniaTest):
    def test_the_wound_words_heavier_first_and_first_of_the_states(self):
        self.assertEqual(sdesc_rules.WOUND_WORDS,
                         ("senseless", "bleeding", "maimed", "wounded"))
        self.assertEqual(sdesc_rules.STATE_WORDS[:4], sdesc_rules.WOUND_WORDS)

    def test_a_wound_word_is_never_dropped(self):
        self.assertTrue(GARMENT_WORDS)  # receipt: the prototypes were read
        count = 0
        for (sex, age), feature, siz, word, garment, hooded in itertools.product(
            sdesc_rules.NOUNS, sdesc_rules.FEATURES, SIZES,
            sdesc_rules.WOUND_WORDS, [None] + GARMENT_WORDS, (False, True),
        ):
            text = compose_text(sex, age, feature, siz, state=word, garment=garment,
                                hooded=hooded)
            if not text.startswith(f"a {word}, "):
                self.fail(f"{word!r} dropped: {text!r}")
            count += 1
        self.assertEqual(count, 4 * 23760)
        # The longest state and core the module docstring names: 36.
        longest = max(
            len(f"a {word}, {core} {noun}")
            for word in sdesc_rules.WOUND_WORDS
            for core in sdesc_rules.FEATURES + (sdesc_rules.HOODED,)
            for noun in sdesc_rules.NOUNS.values()
        )
        self.assertEqual(longest, 36)

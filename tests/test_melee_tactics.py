"""
`tactics`: the setting and the two standing lists (Close Combat
Decomposition ML-T19; CT5, CM1, ML12, MLD4, MLD5, HE3).

- **TestTheShow** -- `tactics` alone: the setting and both lists in full,
  the default when nothing is named, and what was named first.
- **TestTheSetting** -- *aggressive* stored at `db.tactics`; *guarded* the
  Attribute removed (HE3's one form for the default); a setting already
  where it is asked writes nothing; a word that is no setting is the usage.
- **TestTheLists** -- the book's words stored, in the order named; a
  prefix only one row begins with; `defense`; the rows not named follow in
  the default order; case, spaces and a trailing comma.
- **TestTheRefusals** -- an unknown name, the other list's, an ambiguous
  prefix, the same row twice (MLD4), a refusal after a good name, and no
  names: each one line, `db` as it was.
- **TestTheRead** -- `standing_words`: a row added to the data later falls
  in by the default; a stored word that is no row of the side is passed
  over; a creature reads the default.
- **TestTheBody** -- a collapsed body may choose: a choice, not an act.
- **TestTheFight** -- a change between two beats holds at the next (red
  before green: `tactics aggressive`, then the beat at one Combat Action);
  a list named reaches `exchange`.

Every test that writes reads `db` itself, since an answer can be right
while the store is wrong. The exchange's dice are patched as in
tests/test_melee_exchange.py, the beat as in tests/test_melee_defence.py.
Red before green: against `6fba529` there is no `CmdTactics`,
`standing_words`, `set_standing` or `set_tactics`.

    evennia test --settings settings.py tests.test_melee_tactics
"""

from unittest import mock

from evennia.utils.test_resources import EvenniaCommandTestMixin

from world import melee
from tests.test_melee_beat import DIE, EXCHANGE, _Beat
from tests.test_melee_defence import _spending
from tests.test_melee_exchange import _Exchange

DEFAULT_ATTACK = "bypass parry, bypass armour, maximise damage, impale"


def _cmd():
    """The command, imported in the test so a failed import is one test's."""
    from commands.melee_commands import CmdTactics
    return CmdTactics()


def _lines():
    from commands import melee_commands
    return melee_commands


class _Tactics(_Exchange, EvenniaCommandTestMixin):
    """`tactics` typed by char1."""

    def tactics(self, args, expected=None):
        return self.call(_cmd(), args, expected, caller=self.char1)

    def stored(self):
        """What `db` holds: the setting and the two lists."""
        return (self.char1.attributes.get("tactics"),
                self.char1.attributes.get("tactics_attack"),
                self.char1.attributes.get("tactics_defence"))


class TestTheShow(_Tactics):

    def test_the_default(self):
        shown = self.tactics("")
        self.assertIn("Setting   guarded", shown)
        self.assertIn(f"Attack    {DEFAULT_ATTACK}", shown)
        self.assertIn("Defence   enhance parry", shown)
        self.assertEqual(self.stored(), (None, None, None))

    def test_what_was_named_comes_first(self):
        self.tactics("aggressive")
        self.tactics("attack impale, bypass armour")
        shown = self.tactics("")
        self.assertIn("Setting   aggressive", shown)
        self.assertIn("Attack    impale, bypass armour, bypass parry, maximise damage", shown)


class TestTheSetting(_Tactics):

    def test_aggressive_is_stored(self):
        self.tactics("aggressive", _lines().TACTICS_SET[melee.AGGRESSIVE])
        self.assertEqual(self.stored(), (melee.AGGRESSIVE, None, None))
        self.assertEqual(melee.tactics_of(self.char1), melee.AGGRESSIVE)

    def test_guarded_removes_the_attribute(self):
        self.char1.db.tactics = melee.AGGRESSIVE
        self.tactics("Guarded", _lines().TACTICS_SET[melee.GUARDED])
        self.assertFalse(self.char1.attributes.has("tactics"))

    def test_already_writes_nothing(self):
        self.tactics("guarded", _lines().TACTICS_ALREADY.format(word=melee.GUARDED))
        self.assertFalse(self.char1.attributes.has("tactics"))
        self.char1.db.tactics = melee.AGGRESSIVE
        with mock.patch.object(self.char1.attributes, "add") as add:
            self.tactics("aggressive", _lines().TACTICS_ALREADY.format(word=melee.AGGRESSIVE))
        add.assert_not_called()

    def test_a_word_that_is_no_setting_is_the_usage(self):
        self.tactics("berserk", _lines().TACTICS_USAGE)
        self.tactics("aggressive now", _lines().TACTICS_USAGE)
        self.assertEqual(self.stored(), (None, None, None))


class TestTheLists(_Tactics):

    def test_whole_names_are_stored_in_order(self):
        self.tactics("attack impale, bypass armour", _lines().ORDERED.format(
            side="attack",
            words="impale, bypass armour, bypass parry, maximise damage"))
        self.assertEqual(self.stored(),
                         (None, (melee.IMPALE, melee.BYPASS_ARMOUR), None))

    def test_a_prefix_one_row_begins(self):
        self.tactics("attack imp, bypass a, max")
        self.assertEqual(self.char1.db.tactics_attack,
                         (melee.IMPALE, melee.BYPASS_ARMOUR, melee.MAXIMISE_DAMAGE))

    def test_defense_is_defence(self):
        self.tactics("defense enhance", _lines().ORDERED.format(
            side="defence", words="enhance parry"))
        self.assertEqual(self.stored(), (None, None, (melee.ENHANCE_PARRY,)))

    def test_the_rows_not_named_follow_by_the_default(self):
        self.tactics("attack maximise damage")
        self.assertEqual(self.char1.db.tactics_attack, (melee.MAXIMISE_DAMAGE,))
        self.assertEqual(
            melee.standing_words(self.char1, melee.ATTACK),
            (melee.MAXIMISE_DAMAGE, melee.BYPASS_PARRY, melee.BYPASS_ARMOUR, melee.IMPALE))
        self.assertEqual([row.word for row in melee._standing_list(self.char1, melee.ATTACK)],
                         list(melee.standing_words(self.char1, melee.ATTACK)))

    def test_case_spaces_and_a_trailing_comma(self):
        self.tactics("ATTACK   Bypass    ARMOUR ,  impale ,")
        self.assertEqual(self.char1.db.tactics_attack, (melee.BYPASS_ARMOUR, melee.IMPALE))


class TestTheRefusals(_Tactics):

    def test_an_unknown_name(self):
        self.tactics("attack trip", _lines().UNKNOWN.format(
            side="attack", text="trip", words=DEFAULT_ATTACK))
        self.assertEqual(self.stored(), (None, None, None))

    def test_the_other_lists(self):
        self.tactics("attack enhance parry", _lines().OTHER_LIST.format(
            text="enhance parry", other="defence"))
        self.tactics("defence imp", _lines().OTHER_LIST.format(text="imp", other="attack"))
        self.assertEqual(self.stored(), (None, None, None))

    def test_an_ambiguous_prefix(self):
        self.tactics("attack bypass", _lines().AMBIGUOUS.format(
            text="bypass", words="bypass parry or bypass armour"))
        self.assertEqual(self.stored(), (None, None, None))

    def test_the_same_row_twice(self):
        self.tactics("attack imp, impale", _lines().TWICE.format(word=melee.IMPALE))
        self.assertEqual(self.stored(), (None, None, None))

    def test_a_refusal_after_a_good_name_leaves_db_as_it_was(self):
        self.char1.db.tactics_attack = (melee.BYPASS_ARMOUR,)
        self.tactics("attack impale, trip", _lines().UNKNOWN.format(
            side="attack", text="trip", words=DEFAULT_ATTACK))
        self.assertEqual(self.char1.db.tactics_attack, (melee.BYPASS_ARMOUR,))

    def test_no_names_is_the_usage(self):
        self.tactics("attack", _lines().TACTICS_USAGE)
        self.tactics("defence , ,", _lines().TACTICS_USAGE)
        self.assertEqual(self.stored(), (None, None, None))


class TestTheRead(_Tactics):

    def test_a_row_added_later_falls_in_by_the_default(self):
        self.tactics("attack impale")
        later = ("trip opponent",) + melee.ATTACK_ORDER
        with mock.patch.object(melee, "ATTACK_ORDER", later):
            self.assertEqual(
                melee.standing_words(self.char1, melee.ATTACK),
                (melee.IMPALE, "trip opponent", melee.BYPASS_PARRY,
                 melee.BYPASS_ARMOUR, melee.MAXIMISE_DAMAGE))

    def test_a_stored_word_that_is_no_row_of_the_side_is_passed_over(self):
        self.char1.db.tactics_attack = ("trip opponent", melee.ENHANCE_PARRY, melee.IMPALE)
        self.assertEqual(
            melee.standing_words(self.char1, melee.ATTACK),
            (melee.IMPALE, melee.BYPASS_PARRY, melee.BYPASS_ARMOUR, melee.MAXIMISE_DAMAGE))

    def test_a_creature_reads_the_default(self):
        self.assertEqual(melee.standing_words(self.rabbit(), melee.DEFENCE),
                         (melee.ENHANCE_PARRY,))


class TestTheBody(_Tactics):

    def test_a_collapsed_body_may_choose(self):
        self.char1.collapse()
        self.assertTrue(self.char1.db.collapsed)                          # premise
        self.tactics("aggressive", _lines().TACTICS_SET[melee.AGGRESSIVE])
        self.tactics("attack impale")
        self.assertEqual(self.stored(), (melee.AGGRESSIVE, (melee.IMPALE,), None))


class TestTheFight(_Beat, EvenniaCommandTestMixin):

    def beats(self, marker, count):
        """As tests/test_melee_defence.py: how many of `count` beats struck."""
        struck = []
        with mock.patch(EXCHANGE, side_effect=_spending) as exchange, \
                mock.patch(DIE, return_value=1):
            for _ in range(count):
                before = exchange.call_count
                melee._beat(self.char1, marker)
                struck.append(exchange.call_count - before)
                self.now += melee.beat_seconds(self.char1)
        return struck

    def test_aggressive_between_two_beats_holds_at_the_next(self):
        marker = self.begin()
        melee.spend(self.char1)                                           # a parry
        self.assertEqual(self.beats(marker, 1), [0])                      # guarded
        melee.spend(self.char1)                                           # another
        self.assertEqual(melee.actions_left(self.char1), 1)                # premise
        self.call(_cmd(), "aggressive", caller=self.char1)
        self.assertEqual(self.beats(marker, 1), [1])

    def test_a_list_named_reaches_the_exchange(self):
        # By the default the same blow is ('maximise damage',) and its second
        # level lost (test_melee_manoeuvres, a critical spear against no
        # defence): Impale named first leaves Maximise a die to raise.
        self.hold(self.char1, "spear")
        self.call(_cmd(), "attack impale", caller=self.char1)
        self.drain(self.char2)
        record = self.strike(d100=(1, 99, 99), dice=(3, 3))
        self.assertEqual((record.levels, record.manoeuvres, record.rolled),
                         (2, (melee.IMPALE, melee.MAXIMISE_DAMAGE), 9))

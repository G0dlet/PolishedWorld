"""
tests/test_creature_turn_census.py

A creature's turn asks for no class, runs in one thread and names no body by
its key (Dangerous Rooms Decomposition DR-T13; DRD3, DRD5): the census of
tests/test_melee_census.py, read on `world/creature_turn.py`.

WHAT IT READS
-------------
`world/creature_turn.py`, by name: a missing file is an ERROR, so a rename
cannot leave the census reading nothing. Its syntax tree is read by the
fight census's own three readers, imported and not copied, so the two
censuses flag the same things:

- `class_questions` -- `isinstance`, `inherits_from` and `is_typeclass`
  (DRD5: the module asks the body, as the fight does, MLD8);
- `thread_breaks` -- `yield`, `yield from`, `repeat` and `TICKER_HANDLER`
  (DR3: no ticker runs; a creature acts by a delayed call);
- `key_reads` -- every read of `.key`, `.name` or `db_key` (TR3, TR4: a
  line names a body through `$You()` and `names.InSentence`; the flight's
  line names its exit through the mapping).

Each has a planted line here, so a reader that stopped finding would fail
in this module and not only in the fight's.

WHAT IT DOES NOT READ
---------------------
- DR3's list of the ways into a room, DRD6's table: DR-T15's, in this file.
- `delay`: the module's flight is set through `timed_actions.start`, which
  calls it.

    evennia test --settings settings.py tests.test_creature_turn_census
"""

from unittest import TestCase

from tests.test_melee_census import ROOT, class_questions, key_reads, thread_breaks

TURN = "world/creature_turn.py"


def _source():
    return (ROOT / TURN).read_text(encoding="utf-8")


class TestTheTurnAsksTheBody(TestCase):
    def test_the_turn_asks_for_no_class(self):
        self.assertEqual(class_questions(_source()), [])

    def test_the_turn_neither_yields_nor_repeats(self):
        self.assertEqual(thread_breaks(_source()), [])

    def test_the_turn_reads_no_key_or_name(self):
        self.assertEqual(key_reads(_source()), [])

    def test_a_planted_line_is_found_by_each_reader(self):
        planted = (
            (class_questions, "if isinstance(creature, Creature):\n    pass\n",
             ["1: isinstance"]),
            (thread_breaks, "def flee(creature):\n    yield 1\n", ["2: yield"]),
            (thread_breaks, "from evennia import TICKER_HANDLER\n",
             ["1: import TICKER_HANDLER"]),
            (key_reads, 'line = f"{creature.key} bolts."\n', ["1: creature.key"]),
        )
        for reader, source, expected in planted:
            with self.subTest(reader=reader.__name__, source=source):
                self.assertEqual(reader(source), expected)

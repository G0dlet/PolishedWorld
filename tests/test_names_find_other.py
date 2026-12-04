"""
`names.find_other`: whom a command finds (Close Combat Decomposition ML-T16;
MLD11, ML17, TR2).

- **TestFindOther** -- `me` and `self` before the search; the search over the
  room without the caller, so a word the caller shares finds the other, a
  word only the caller has finds nobody, and a multimatch counts no caller;
  a Builder's own `#dbref` is the caller; a `#dbref` from another room is
  `NOT_HERE`, one in the room is found, and a player's `#dbref` is searched
  as a name; `here` is the room, read before the search (rpsystem cannot
  read the object Evennia hands on for it).

`find_other` is called directly, the caller's `msg` read through a mock.
char1 is a Developer (Evennia's test fixture), char2 has no permission, and
char3 stands in the room too. Every test gives the short descriptions it
reads, so no test names a body by its key: a Builder's search falls back to
the key when no short description matches (rpsystem.py:1346), and `Char`
begins `Char2`.

Red before green: against `d4e14fe` the module does not import --
`find_other` does not exist -- so it is one import error, not red tests.
The red tests of the behaviour are `attack`'s, `treat`'s and `operate`'s
shared word.
"""

from unittest import mock

from evennia import create_object
from evennia.utils.test_resources import EvenniaTest

from world import names

CHARACTER = "typeclasses.characters.Character"
YOUTH = "a lean, grey-eyed youth"


class TestFindOther(EvenniaTest):
    character_typeclass = CHARACTER

    def setUp(self):
        super().setUp()
        self.char3 = create_object(CHARACTER, key="Char3", location=self.room1,
                                   home=self.room1)
        self.addCleanup(lambda: self.char3.pk and self.char3.delete())
        self.char1.sdesc.add("a weathered woman")
        self.char2.sdesc.add("a broad-shouldered man")
        self.char3.sdesc.add("a stooped elder")

    def find(self, text, caller=None):
        """`find_other` as `caller` (char1); (the body, what the caller heard)."""
        caller = caller or self.char1
        with mock.patch.object(caller, "msg") as msg:
            found = names.find_other(caller, text)
        return found, [call.args[0] if call.args else call.kwargs.get("text")
                       for call in msg.call_args_list]

    def test_me_and_self_are_the_caller_unsearched(self):
        for text in ("me", "self", " Me "):
            with self.subTest(text=text), \
                    mock.patch.object(self.char1, "search") as search:
                self.assertIs(names.find_other(self.char1, text), self.char1)
                search.assert_not_called()

    def test_a_shared_word_finds_the_other(self):
        self.char1.sdesc.add(YOUTH)
        self.char2.sdesc.add(YOUTH)
        self.assertEqual(self.find("youth"), (self.char2, []))

    def test_a_word_only_the_caller_has_finds_nobody(self):
        self.char1.sdesc.add(YOUTH)
        found, said = self.find("youth")
        self.assertIsNone(found)
        self.assertEqual(len(said), 1)                         # Evennia's own line
        self.assertIn("youth", said[0])
        self.assertNotIn(names.NOT_HERE, said)

    def test_a_multimatch_counts_no_caller(self):
        for char in (self.char1, self.char2, self.char3):
            char.sdesc.add(YOUTH)
        found = {self.find("1-youth")[0], self.find("2-youth")[0]}
        self.assertEqual(found, {self.char2, self.char3})
        self.assertIsNone(self.find("3-youth")[0])

    def test_a_builders_own_dbref_is_the_caller(self):
        self.assertEqual(self.find(self.char1.dbref), (self.char1, []))

    def test_a_dbref_from_another_room_is_not_here(self):
        self.char3.location = self.room2
        self.assertEqual(self.find(self.char3.dbref), (None, [names.NOT_HERE]))

    def test_a_dbref_in_the_room_is_found(self):
        self.assertEqual(self.find(self.char3.dbref), (self.char3, []))

    def test_a_players_dbref_is_searched_as_a_name(self):
        found, said = self.find(self.char3.dbref, caller=self.char2)
        self.assertIsNone(found)
        self.assertEqual(len(said), 1)                         # Evennia's own line
        self.assertNotIn(names.NOT_HERE, said)

    def test_here_is_the_room_unsearched(self):
        with mock.patch.object(self.char1, "search") as search:
            self.assertIs(names.find_other(self.char1, "here"), self.room1)
        search.assert_not_called()

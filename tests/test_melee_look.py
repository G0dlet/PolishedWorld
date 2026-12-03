"""
A fighter in `look` (Close Combat Decomposition ML-T25; ML16, MLD10).

`look` at a character who is attacking shows one line after the held line,
*X is attacking Y.*: X as the held line names it, Y through ML-T4's
`name_in_sentence` as the looker reads it, and *you* to the target itself
(ML-T25's STOPP 0, choices 1-3).

    TestTheLine   a stranger and a recognised looker; a character as the
                  target, read by a third and by the target itself; the
                  attacker's own look; the order after the clothes and the
                  held line
    TestNoLine    a record whose slot moved on (`stop`); a target gone from
                  the room, or deleted, while the record still holds; an
                  attacker and a target both in no room; the body that only
                  defends

The fight is begun by `melee.begin` with every `delay` patched (`_Beat`), so
the slot and the intent stand and no blow falls. Every character counts as
puppeted (`_accounts`), so no fixture body is a statue: a statue never
reaches `get_display_desc` (`TestLook.test_a_statue_shows_nothing_held` in
tests/test_gear_display.py holds that path). The lines are typed here by
hand.

Red before green: against `f295e3e`'s code the six of TestTheLine fail, and
the five of TestNoLine pass -- they hold what must not change.

    evennia test --settings settings.py tests.test_melee_look
"""

from evennia.utils.ansi import strip_ansi
from evennia.utils.create import create_object

from tests.names_fixture import describe, shown
from tests.test_melee_beat import _Beat
from tests.test_melee_exchange import CHARACTER
from tests.test_melee_leave import _accounts
from world import timed_actions


def _capital(name):
    return name[:1].upper() + name[1:]


class _Look(_Beat):
    """char1 attacks; char2 and char3 look on, every one of them puppeted."""

    def setUp(self):
        super().setUp()
        accounts = _accounts(self.char1)
        accounts.start()
        self.addCleanup(accounts.stop)
        self.char3 = create_object(CHARACTER, key="Char3", location=self.room1,
                                   home=self.room1)
        self.addCleanup(lambda: self.char3.pk and self.char3.delete())
        describe(self.char1, self.char2, self.char3)

    def look(self, target, looker):
        return strip_ansi(target.return_appearance(looker))

    def fighting(self, looker):
        """What `looker` reads of char1 after `is attacking`, or None."""
        for line in self.look(self.char1, looker).splitlines():
            if " is attacking " in line:
                return line
        return None


class TestTheLine(_Look):
    def test_a_stranger_reads_the_attacker_and_the_rabbit(self):
        self.begin()
        self.assertEqual(
            self.fighting(self.char2),
            f"{_capital(shown(self.char1))} is attacking the rabbit.")

    def test_a_looker_who_knows_the_attacker_reads_the_name(self):
        self.char2.recog.add(self.char1, "Mia")
        self.begin()
        self.assertEqual(self.fighting(self.char2), "Mia is attacking the rabbit.")

    def test_a_third_reads_a_character_target_as_it_knows_it(self):
        self.begin(self.char2)
        self.assertEqual(
            self.fighting(self.char3),
            f"{_capital(shown(self.char1))} is attacking {shown(self.char2)}.")

    def test_the_target_reads_you(self):
        self.begin(self.char2)
        self.assertEqual(
            self.fighting(self.char2),
            f"{_capital(shown(self.char1))} is attacking you.")

    def test_the_attacker_reads_its_own_line(self):
        self.begin()
        self.assertEqual(self.fighting(self.char1), "Char is attacking the rabbit.")

    def test_the_line_comes_after_the_clothes_and_the_held_line(self):
        self.hold(self.char1, "club")
        self.begin()
        text = self.look(self.char1, self.char2)
        self.assertIn("is attacking", text)
        self.assertLess(text.index("is wearing"), text.index("is holding"))
        self.assertLess(text.index("is holding"), text.index("is attacking"))
        self.assertTrue(text.rstrip().endswith("is attacking the rabbit."), text)


class TestNoLine(_Look):
    def test_a_record_whose_slot_moved_on_shows_nothing(self):
        self.begin()
        timed_actions.interrupt(self.char1)
        self.assertIsNone(self.fighting(self.char2))

    def test_a_target_gone_from_the_room_is_not_named(self):
        self.begin()
        self.target.location = self.room2
        self.assertIsNone(self.fighting(self.char2))

    def test_a_deleted_target_is_not_named(self):
        self.begin()
        self.target.delete()
        self.assertIsNone(self.fighting(self.char2))

    def test_an_attacker_and_a_target_in_no_room(self):
        self.begin()
        self.char1.location = None
        self.target.location = None
        self.assertIsNone(self.fighting(self.char1))

    def test_the_body_that_only_defends_has_no_line(self):
        self.begin(self.char2)
        self.assertNotIn("is attacking", self.look(self.char2, self.char3))

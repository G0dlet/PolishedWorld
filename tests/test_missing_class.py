"""
tests/test_missing_class.py

A thing whose class the running code does not have (BACKLOG *A thing whose
class is missing holds everyone in its room*; roadmap Rev 150, *Next*).

When a stored path names no class, Evennia logs the import and gives the
object its own `DefaultObject` (typeclasses/models.py, `set_class_from_
typeclass`), which has none of `ObjectParent`'s answers. It comes when a tag
is taken back past a class it added. The fight and the creature's turn ask
every thing in a room, so one such thing kept everyone there.

- **TestTheThing** -- the fixture is what the database gives: read again with
  a path that names no class, it is a `DefaultObject` and has no answer.
- **TestAWalk** -- a character walks out past it, and in to it.
- **TestTheFight** -- who attacks a body is still found beside it.
- **TestACreature** -- a wolf beside it looks, chooses and warns its prey.

Red before green: against `c360c0a` the walk is refused, and the rest raise
an AttributeError or log one.

    evennia test --settings settings.py tests.test_missing_class
"""

from unittest import mock

from evennia.objects.models import ObjectDB
from evennia.objects.objects import DefaultObject
from evennia.utils.create import create_object

from typeclasses.objects import ObjectParent
from world import creature_turn, fight
from tests.test_creature_turn_flight import TRACE
from tests.test_creature_turn_look import OBJECT
from tests.test_creature_turn_prey import LINE, _Prey
from tests.test_fight_beat import DIE

GONE = "typeclasses.resources.NoSuchClass"


class _Missing(_Prey):
    """A pot in room1 whose stored path names no class, beside the wolf."""

    def setUp(self):
        super().setUp()
        self.char2.location = self.room2
        self.pot = self.without_a_class("pot", self.room1)

    def without_a_class(self, key, room):
        """An object saved, its path changed in the database, and read again."""
        thing = create_object(OBJECT, key=key, location=room)
        pk = thing.pk
        thing.flush_from_cache(force=True)
        ObjectDB.objects.filter(pk=pk).update(db_typeclass_path=GONE)
        room.contents_cache.init()
        with mock.patch("evennia.typeclasses.models.log_trace"):
            thing = ObjectDB.objects.get(pk=pk)
        self.addCleanup(lambda: thing.pk and thing.delete())
        self.assertIn(thing, room.contents)
        return thing


class TestTheThing(_Missing):

    def test_it_is_evennias_own_object_and_answers_nothing(self):
        self.assertIs(type(self.pot), DefaultObject)
        self.assertNotIsInstance(self.pot, ObjectParent)
        for question in ("is_body", "may_hold_slot", "is_prey", "has_temper"):
            self.assertFalse(hasattr(self.pot, question), question)


class TestAWalk(_Missing):

    def test_a_character_walks_out_past_it(self):
        self.char1.location = self.room1
        exit_ = self.room1.exits[0]
        self.assertTrue(self.char1.move_to(exit_.destination, move_type="traverse",
                                           exit_obj=exit_))
        self.assertIs(self.char1.location, self.room2)

    def test_and_in_to_it_with_nothing_logged(self):
        with mock.patch(TRACE) as trace:
            self.walk_in(self.char1)
            self.look()
        trace.assert_not_called()


class TestTheFight(_Missing):

    def test_who_attacks_a_body_is_still_found(self):
        self.walk_in(self.char1)
        with mock.patch(DIE, return_value=5):
            self.assertIsNotNone(fight.begin(self.char1, self.wolf))
        self.assertEqual(fight.attackers_of(self.wolf), [self.char1])

    def test_a_body_nobody_attacks_is_in_no_fight(self):
        self.char1.location = self.room1
        self.assertFalse(fight.fight_holds(self.char1))


class TestACreature(_Missing):

    def test_a_wolf_beside_it_warns_its_prey(self):
        self.walk_in(self.char1)
        self.assertEqual(self.look(), [self.wolf])
        self.assertEqual(self.seen[self.char1], [LINE])

    def test_the_pot_is_no_prey(self):
        self.char1.location = self.room2
        self.assertEqual(creature_turn._candidates(self.wolf), [])
        self.walk_in(self.char1)
        self.assertIs(self.choose(), self.char1)

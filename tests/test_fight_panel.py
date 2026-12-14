"""
The fight in the panel (Character Panel Decomposition CL-T8; CLD5).

`char["combat_actions"]` is None outside a fight and `{"max": n}` in one,
`n` the pool's size (`fight.pool_size`); a body is in a fight when it has
an intent or is the told target of one (`fight.fight_holds`; CL-T8's
STOPP 0, val 2). The fight tells each body whose answer may change through
`at_fight_changed()`, which a character answers with `push_soon(self,
"char")` and a creature with nothing (val 1). Each class names what it
pressures:

- **TestTheField** -- outside a fight; an attacker; a target with no
  intent of its own; a shield's one more; the size and not what is left;
  Exhausted; an aim's target before and after it is told; a reload, whose
  `ndb` is gone, read at the next push.
- **TestTheDoors** -- the pushes at each door STOPP 0 named, to both bodies:
  `begin`, a turn to another target, an end at the beat (the target gone),
  an interrupt (`stop`), a logout; an aim, whose target hears nothing until
  it is told; none at a beat that changes nothing; a creature, attacker or
  target, never pushed.

`world.client_state.push_soon` is patched and read: the send itself is
tests/test_client_state.py's. The beat is called by hand, the exchange
patched (tests/test_fight_beat.py's `_Beat`).

Red before green: against `c1b5a0f` an attacker's `char` has no
`combat_actions` (`KeyError`).

    evennia test --settings settings.py tests.test_fight_panel
"""

from contextlib import contextmanager
from unittest import mock

from world import client_state, fight, timed_actions

from tests.test_fight_beat import _Beat, _record

PUSH_SOON = "world.client_state.push_soon"


def _field(body):
    return client_state.char_snapshot(body)["combat_actions"]


class _Panel(_Beat):
    """
    char1 attacks; `pushed()` records who was sent `char`, in order. Both
    characters have a player (char2 has none in the fixture, and the beat
    refuses a statue, HV7) and player against player is open (PV1): the
    beat asks both, and char2 is the target with a panel.
    """

    def setUp(self):
        super().setUp()
        for patcher in (
                mock.patch.object(type(self.char1), "has_account",
                                  new_callable=mock.PropertyMock, return_value=True),
                mock.patch("world.haven.pvp_open", return_value=True)):
            patcher.start()
            self.addCleanup(patcher.stop)

    @contextmanager
    def pushed(self):
        record = []
        with mock.patch(PUSH_SOON) as push_soon:
            yield record
        record.extend((call.args[0], call.args[1:]) for call in push_soon.call_args_list)

    def begin_on(self, target, **kwargs):
        with mock.patch("world.fight.randint", return_value=5):
            return fight.begin(self.char1, target, **kwargs)


class TestTheField(_Panel):
    def test_outside_a_fight_it_is_none(self):
        self.assertIsNone(_field(self.char1))

    def test_an_attacker_has_the_pool_size(self):
        self.begin()
        self.assertEqual(_field(self.char1), {"max": fight.pool_size(self.char1)})

    def test_a_target_with_no_intent_is_in_a_fight(self):
        self.begin_on(self.char2)
        self.assertIsNone(fight.intent_of(self.char2))                 # premise
        self.assertEqual(_field(self.char2), {"max": fight.pool_size(self.char2)})

    def test_a_shield_gives_one_more(self):
        self.hold(self.char1, "club", "right")
        self.hold(self.char1, "target_shield", "left")
        own = self.char1.combat_actions_max()
        self.begin()
        self.assertEqual(_field(self.char1), {"max": own + 1})

    def test_the_size_and_not_what_is_left(self):
        self.begin()
        self.drain(self.char1)
        self.assertEqual(fight.actions_left(self.char1), 0)            # premise
        self.assertEqual(_field(self.char1), {"max": fight.pool_size(self.char1)})

    def test_exhausted_reads_the_smaller_pool(self):
        self.char1.stats.dex.base = 13
        self.char1.stats.int.base = 12
        fresh = fight.pool_size(self.char1)
        self.char1.traits.fatigue.current = 15
        self.assertEqual(self.char1.fatigue_desc().lower(), "exhausted")   # premise
        self.begin()
        self.assertEqual(_field(self.char1), {"max": fresh - 1})

    def test_an_aims_target_is_in_a_fight_once_told(self):
        self.begin_on(self.char2, how=fight.HOW_SHOT, aim=True)
        self.assertIsNone(_field(self.char2))
        self.assertEqual(_field(self.char1), {"max": fight.pool_size(self.char1)})
        fight._tell(self.char1, fight.intent_of(self.char1), self.char2, self.room1)
        self.assertEqual(_field(self.char2), {"max": fight.pool_size(self.char2)})

    def test_a_reload_reads_none_at_the_next_push(self):
        # A reload empties `ndb` and drops the pending call (CT7): the slot
        # and the intent are gone, as here, and the field follows.
        self.begin_on(self.char2)
        self.char1.nattributes.clear()
        self.assertIsNone(_field(self.char1))
        self.assertIsNone(_field(self.char2))


class TestTheDoors(_Panel):
    def test_begin_pushes_the_attacker_and_the_target(self):
        with self.pushed() as sent:
            self.begin_on(self.char2)
        self.assertEqual(sent, [(self.char1, ("char",)), (self.char2, ("char",))])

    def test_a_beat_that_changes_nothing_pushes_nothing(self):
        marker = self.begin_on(self.char2)
        with self.pushed() as sent:
            for _ in range(3):
                self.beat(marker)
        self.assertTrue(timed_actions.is_current(self.char1, marker))  # premise
        self.assertEqual(sent, [])

    def test_the_end_when_the_target_has_left_pushes_both(self):
        marker = self.begin_on(self.char2)
        self.char2.move_to(self.room2, quiet=True)
        with self.pushed() as sent:
            fight._beat(self.char1, marker)
        self.assertIsNone(timed_actions.is_busy(self.char1))           # premise: GONE
        self.assertEqual(sent, [(self.char1, ("char",)), (self.char2, ("char",))])
        self.assertIsNone(_field(self.char1))
        self.assertIsNone(_field(self.char2))

    def test_the_end_by_a_kill_pushes_both(self):
        marker = self.begin_on(self.char2)
        with self.pushed() as sent:
            self.beat(marker, result=_record(dies=True))
        self.assertEqual(sent, [(self.char1, ("char",)), (self.char2, ("char",))])

    def test_stop_pushes_both(self):
        self.begin_on(self.char2)
        with self.pushed() as sent:
            timed_actions.interrupt(self.char1)
        self.assertEqual(sent, [(self.char1, ("char",)), (self.char2, ("char",))])
        self.assertIsNone(_field(self.char2))

    def test_a_turn_pushes_the_old_target_and_the_new(self):
        self.begin_on(self.char2)
        with self.pushed() as sent:
            fight.turn_to(self.char1, self.target)
        self.assertEqual(sent, [(self.char2, ("char",))])              # the rabbit: none
        self.assertIsNone(_field(self.char2))
        self.assertEqual(_field(self.char1), {"max": fight.pool_size(self.char1)})

    def test_a_turn_to_a_character_pushes_it(self):
        self.begin()
        with self.pushed() as sent:
            fight.turn_to(self.char1, self.char2)
        self.assertEqual(sent, [(self.char2, ("char",))])

    def test_an_aims_target_is_pushed_when_told(self):
        with self.pushed() as sent:
            self.begin_on(self.char2, how=fight.HOW_SHOT, aim=True)
        self.assertEqual(sent, [(self.char1, ("char",))])
        with self.pushed() as sent:
            fight._tell(self.char1, fight.intent_of(self.char1), self.char2, self.room1)
        self.assertEqual(sent, [(self.char2, ("char",))])

    def test_a_logout_pushes_the_target(self):
        self.begin_on(self.char2)
        with mock.patch.object(type(self.char1), "has_account",
                               new_callable=mock.PropertyMock, return_value=False), \
                mock.patch.object(self.char1.sessions, "count", return_value=0), \
                mock.patch.object(type(self.char1), "turn_to_stone"):
            with self.pushed() as sent:
                self.char1.at_post_unpuppet()
            self.assertIsNone(_field(self.char2))
        self.assertEqual(sent, [(self.char2, ("char",))])

    def test_a_creature_attacking_is_not_pushed(self):
        with self.pushed() as sent, mock.patch("world.fight.randint", return_value=5):
            fight.begin(self.target, self.char1)
        self.assertEqual(sent, [(self.char1, ("char",))])
        self.assertEqual(_field(self.char1), {"max": fight.pool_size(self.char1)})

    def test_a_creature_attacked_is_not_pushed(self):
        with self.pushed() as sent:
            self.begin()
        self.assertEqual(sent, [(self.char1, ("char",))])

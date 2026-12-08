"""
The fight's beat: `attack`'s machinery in `world/melee.py`, from the
Initiative to the last line (Close Combat Decomposition ML-T14a; CT1-CT7,
ML3, ML8, ML19, MLD2, MLD7).

- **TestOpeningWait** -- the book's Initiative on the round's clock (ML3):
  Strike Rank 11, 4 and -4 at the die's two ends, the floor, and a hold
  that puts the first blow later (MLD7). A character's Strike Rank, read
  through `body.derived` by its `strike_rank_value` (Dangerous Rooms
  DR-T10); a creature's is tests/test_melee_strike_rank.py's.
- **TestBegin** -- the slot taken at the wait with the fight's key and
  label; the intent, the attacker's stamp and the room's line written after
  it, as the attacker, the target and a bystander read the line; a busy slot
  writes nothing (MLD2); the Initiative rolled once.
- **TestTheIntent** -- no record, an old marker, `attackers_of` reading the
  room, and a logged-out attacker not counted (ML8 (2), MLD7); a creature
  whose intent names the target counted, and a stone in the room asked
  (Dangerous Rooms DR-T1; DR2).
- **TestTheBeat** -- one exchange and the next call at the beat; no
  Initiative at a beat; a senseless target struck on (HB1); a hold that
  strikes nothing and calls again at its time; an empty pool that goes on.
- **TestTheEnds** -- each way a fight ends at a beat (ML19, TR2, MLD2): a
  death by the blow, a target deleted or in another room, a haven set under
  the fight, the attacker collapsed, senseless or logged out, an old marker,
  an exchange that raises, and a fight ended during the exchange.
- **TestTheSlot** -- the fight is the slot's (CT6): a walk and `stop` end
  it with its own lines, and `rest` and any other action are refused.

`world.melee.delay` and `world.timed_actions.delay` are patched and the
beat is called by hand (§3: nothing is driven through the reactor).
`world.melee.randint` is the Initiative's 1D10 here, and the exchange is
patched in the beat's tests: its own tests are tests/test_melee_exchange.py.
The patched answer, `_record()`, is a real `Exchange` (ML-T15), since the
beat says its line from it: a miss, or a death, whose line is the body's.

A reload is not tested: `ndb` and a `delay` that is not persistent (`start`'s
default) die with the process, which is CT7, and a test could not show it.

Red before green: against `39fca2f` every test errors, since `world.melee`
has no `begin`, `opening_wait`, `intent_of`, `attackers_of` or `_beat`.

    evennia test --settings settings.py tests.test_melee_beat
"""

from contextlib import contextmanager
from unittest import mock

from evennia.utils.create import create_object

from world import melee, timed_actions
from tests.test_melee_exchange import START, _Exchange

DIE = "world.melee.randint"
EXCHANGE = "world.melee.exchange"


@contextmanager
def heard(*bodies):
    """Collect each body's messages as plain text, the funcparser's tuple read."""
    seen = {body: [] for body in bodies}
    originals = {body: body.msg for body in bodies}

    def collector(body):
        def collect(text="", *args, **kwargs):
            seen[body].append(text[0] if isinstance(text, tuple) else str(text))
        return collect

    for body in bodies:
        body.msg = collector(body)
    try:
        yield seen
    finally:
        for body, original in originals.items():
            body.msg = original


def _record(dies=False):
    """
    An exchange's answer, a real `Exchange`, since the beat says its line
    from it (ML-T15): a miss, or a hit whose door answers a death -- whose
    line is the body's, so the beat adds none.
    """
    return melee.Exchange(
        style=None, weapon=None, defence=melee.EVADE, parry=None,
        modifiers=melee.Modifiers(0, 0, False), attack=None, defended=None,
        winner=None, levels=0, hit=dies, location=None, rolled=3 if dies else 0,
        parried=0, armour=0, through=3 if dies else 0,
        outcome={"dies": True} if dies else None,
        attacker_improved=None, defender_improved=None)


class _Beat(_Exchange):
    """char1 attacks a rabbit; the clock, the dice and the delays in hand."""

    def setUp(self):
        super().setUp()
        patcher = mock.patch("world.melee.delay")
        self.delay = patcher.start()
        self.addCleanup(patcher.stop)
        self.target = self.rabbit()

    def begin(self, target=None, die=5):
        with mock.patch(DIE, return_value=die):
            return melee.begin(self.char1, target or self.target)

    def beat(self, marker, result=None):
        """
        One beat with the exchange replaced; the mock is kept for reading. The
        die at 1, so a wait rolled at a beat (MLM55) is never char1's beat,
        2.5 s: at 5 it would be.
        """
        with mock.patch(EXCHANGE, return_value=result or _record()) as self.exchange, \
                mock.patch(DIE, return_value=1):
            melee._beat(self.char1, marker)


class TestOpeningWait(_Exchange):

    def wait(self, strike_rank, die):
        with mock.patch("world.body.derived", return_value={"strike_rank": strike_rank}), \
                mock.patch(DIE, return_value=die):
            return melee.opening_wait(self.char1)

    def test_strike_rank_11(self):
        for die, seconds in ((1, 3.0), (10, 1.5)):
            with self.subTest(die=die):
                self.assertAlmostEqual(self.wait(11, die), seconds)

    def test_strike_rank_4(self):
        for die, seconds in ((1, 25 / 6), (10, 8 / 3)):
            with self.subTest(die=die):
                self.assertAlmostEqual(self.wait(4, die), seconds)

    def test_strike_rank_minus_4(self):
        for die, seconds in ((1, 5.5), (10, 4.0)):
            with self.subTest(die=die):
                self.assertAlmostEqual(self.wait(-4, die), seconds)

    def test_the_floor(self):
        self.assertEqual(self.wait(18, 10), melee.OPENING_FLOOR)

    def test_a_hold_puts_the_first_blow_later(self):
        self.char1.ndb.melee_hold_until = START + 4.0
        self.assertAlmostEqual(self.wait(11, 10), 4.0)


class TestBegin(_Beat):

    def test_the_slot_is_taken_at_the_wait(self):
        with mock.patch("world.melee.opening_wait", return_value=2.5):
            marker = self.begin()
        record = timed_actions.is_busy(self.char1)
        self.assertIs(record.marker, marker)
        self.assertEqual((record.key, record.label), ("attack", "attacking"))
        self.assertEqual(record.interrupt_msg, melee.BROKEN_OFF)
        # char1's call, then the rabbit's flight at the same patched wait
        # (Dangerous Rooms DR-T13).
        self.assertEqual(timed_actions.delay.call_args_list[0],
                         mock.call(2.5, melee._beat, self.char1, marker))
        self.assertEqual(timed_actions.delay.call_count, 2)

    def test_the_intent_the_stamp_and_the_line(self):
        with heard(self.char1, self.char2) as seen:
            marker = self.begin()
        intent = melee.intent_of(self.char1)
        self.assertIs(intent.marker, marker)
        self.assertIs(intent.target, self.target)
        self.assertIsNotNone(self.char1.db.fought_at)
        self.assertEqual(seen[self.char1], ["You go for the rabbit."])
        self.assertEqual(len(seen[self.char2]), 1)
        self.assertTrue(seen[self.char2][0].endswith(" goes for the rabbit."), seen[self.char2])

    def test_the_target_reads_you(self):
        with heard(self.char2) as seen:
            self.begin(target=self.char2)
        self.assertEqual(len(seen[self.char2]), 1)
        self.assertTrue(seen[self.char2][0].endswith(" goes for you."), seen[self.char2])

    def test_a_busy_slot_writes_nothing(self):
        timed_actions.start(self.char1, "rest", 60, lambda *args: None, label="resting")
        with heard(self.char1, self.char2) as seen:
            self.assertIsNone(self.begin())
        self.assertIsNone(self.char1.ndb.melee)
        self.assertIsNone(self.char1.db.fought_at)
        self.assertEqual(seen[self.char1], ["You are already resting."])
        self.assertEqual(seen[self.char2], [])

    def test_the_initiative_is_rolled_once(self):
        # Once for char1; the second 1D10 is the rabbit's own, for its
        # flight (Dangerous Rooms DR-T13). A rabbit that cannot flee rolls none.
        with mock.patch(DIE, return_value=5) as die:
            melee.begin(self.char1, self.target)
        self.assertEqual(die.call_args_list, [mock.call(1, 10)] * 2)
        self.target.strike_rank = None
        for body in (self.char1, self.target):
            timed_actions.interrupt(body)
        with mock.patch(DIE, return_value=5) as die:
            melee.begin(self.char1, self.target)
        die.assert_called_once_with(1, 10)


class TestTheIntent(_Beat):

    def test_no_record(self):
        self.assertIsNone(melee.intent_of(self.char1))

    def test_an_old_marker_is_no_intent(self):
        self.begin()
        timed_actions.interrupt(self.char1)
        timed_actions.start(self.char1, "rest", 60, lambda *args: None, label="resting")
        self.assertIsNotNone(self.char1.ndb.melee)                   # premise: never cleaned
        self.assertIsNone(melee.intent_of(self.char1))

    def test_who_attacks_is_read_from_the_room(self):
        self.begin()
        other = self.rabbit()
        self.assertEqual(melee.attackers_of(self.target), [self.char1])
        self.assertEqual(melee.attackers_of(other), [])

    def test_a_logged_out_attacker_is_not_counted(self):
        self.begin()
        with mock.patch.object(type(self.char1), "has_account",
                               new_callable=mock.PropertyMock, return_value=False):
            self.assertEqual(melee.attackers_of(self.target), [])

    def test_a_creature_whose_intent_names_the_target_is_counted(self):
        # DRM5: `attackers_of` still asking `has_account`. Against `7bf069b`
        # a creature was passed over. Its intent is written by hand: the
        # creature's own beginning is DR-T17's.
        beast = self.rabbit()
        with mock.patch("world.timed_actions.delay"):
            marker = timed_actions.start(beast, "attack", 5, lambda *args: None)
        setattr(beast.ndb, "melee", melee.Intent(marker, self.char1))
        self.assertEqual(melee.attackers_of(self.char1), [beast])
        beast.delete()
        self.assertEqual(melee.attackers_of(self.char1), [])

    def test_a_stone_in_the_room_is_asked_and_passed_over(self):
        # `ObjectParent.may_hold_slot` answers False for everything that is
        # no body; without it the read raises.
        self.begin()
        create_object("typeclasses.objects.Object", key="stone", location=self.room1)
        self.assertEqual(melee.attackers_of(self.target), [self.char1])


class TestTheBeat(_Beat):

    def test_one_exchange_and_the_next_call_at_the_beat(self):
        marker = self.begin()
        self.beat(marker)
        self.exchange.assert_called_once_with(self.char1, self.target)
        self.delay.assert_called_once_with(
            melee.beat_seconds(self.char1), melee._beat, self.char1, marker)

    def test_no_initiative_at_a_beat(self):
        marker = self.begin()
        with mock.patch(EXCHANGE, return_value=_record()), \
                mock.patch(DIE, return_value=5) as die:
            melee._beat(self.char1, marker)
        die.assert_not_called()

    def test_a_senseless_target_is_struck_on(self):
        marker = self.begin()
        with mock.patch.object(self.target, "is_helpless", return_value=True):
            self.beat(marker)
        self.exchange.assert_called_once_with(self.char1, self.target)
        self.assertIs(timed_actions.is_busy(self.char1).marker, marker)

    def test_a_hold_strikes_nothing_and_calls_again_at_its_time(self):
        marker = self.begin()
        self.char1.ndb.melee_hold_until = START + 1.5
        self.beat(marker)
        self.exchange.assert_not_called()
        self.delay.assert_called_once_with(1.5, melee._beat, self.char1, marker)

    def test_an_empty_pool_goes_on(self):
        marker = self.begin()
        with mock.patch(EXCHANGE, return_value=None):
            melee._beat(self.char1, marker)
        self.assertIs(timed_actions.is_busy(self.char1).marker, marker)
        self.delay.assert_called_once()


class TestTheEnds(_Beat):

    def assertEnded(self, marker):
        self.assertIsNone(timed_actions.is_busy(self.char1))
        self.delay.assert_not_called()

    def test_a_death_by_the_blow_says_nothing_more(self):
        marker = self.begin()
        with heard(self.char1, self.char2) as seen:
            self.beat(marker, _record(dies=True))
        self.assertEnded(marker)
        self.assertEqual((seen[self.char1], seen[self.char2]), ([], []))

    def test_a_target_deleted(self):
        marker = self.begin()
        self.target.delete()
        with heard(self.char1, self.char2) as seen:
            self.beat(marker)
        self.exchange.assert_not_called()
        self.assertEnded(marker)
        self.assertEqual(seen[self.char1], [melee.GONE])
        self.assertTrue(seen[self.char2][0].endswith(" stops fighting."), seen[self.char2])

    def test_a_target_in_another_room_is_not_struck(self):
        marker = self.begin()
        self.target.location = self.room2
        with heard(self.char1) as seen:
            self.beat(marker)
        self.exchange.assert_not_called()
        self.assertEnded(marker)
        self.assertEqual(seen[self.char1], [melee.GONE])

    def test_a_haven_set_under_the_fight(self):
        marker = self.begin()
        self.room1.db.is_haven = True
        with heard(self.char1) as seen:
            self.beat(marker)
        self.exchange.assert_not_called()
        self.assertEnded(marker)
        self.assertEqual(seen[self.char1], ["No hand is raised in a haven."])

    def test_the_attacker_collapsed(self):
        marker = self.begin()
        self.char1.db.collapsed = True
        with heard(self.char1) as seen:
            self.beat(marker)
        self.exchange.assert_not_called()
        self.assertEnded(marker)
        self.assertEqual(seen[self.char1], [])

    def test_the_attacker_senseless(self):
        marker = self.begin()
        self.char1.db.wound_unconscious = {"location": "head", "until": 2_000_000.0}
        self.beat(marker)
        self.exchange.assert_not_called()
        self.assertEnded(marker)

    def test_the_attacker_logged_out(self):
        marker = self.begin()
        with mock.patch.object(type(self.char1), "has_account",
                               new_callable=mock.PropertyMock, return_value=False):
            self.beat(marker)
        self.exchange.assert_not_called()
        self.assertEnded(marker)

    def test_an_old_marker_does_nothing(self):
        old = self.begin()
        timed_actions.interrupt(self.char1)
        marker = self.begin()
        self.beat(old)
        self.exchange.assert_not_called()
        self.delay.assert_not_called()
        self.assertIs(timed_actions.is_busy(self.char1).marker, marker)

    def test_an_exchange_that_raises_ends_the_fight(self):
        marker = self.begin()
        with mock.patch(EXCHANGE, side_effect=RuntimeError("boom")), \
                mock.patch("world.melee.logger.log_trace") as trace, \
                heard(self.char1) as seen:
            melee._beat(self.char1, marker)
        trace.assert_called_once()
        self.assertEnded(marker)
        self.assertEqual(seen[self.char1], [melee.BROKEN_OFF])

    def test_a_fight_ended_during_the_exchange_calls_no_more(self):
        marker = self.begin()

        def walk_off(attacker, defender):
            timed_actions.interrupt(attacker)
            return _record()

        with mock.patch(EXCHANGE, side_effect=walk_off):
            melee._beat(self.char1, marker)
        self.assertEnded(marker)


class TestTheSlot(_Beat):

    def test_a_walk_ends_the_fight_with_its_lines(self):
        self.begin()
        with heard(self.char1, self.char2) as seen:
            self.char1.move_to(self.room2)
        self.assertIsNone(timed_actions.is_busy(self.char1))
        self.assertIn(melee.BROKEN_OFF, seen[self.char1])
        self.assertTrue(any(line.endswith(" stops fighting.") for line in seen[self.char2]),
                        seen[self.char2])

    def test_stop_ends_the_fight_with_its_line(self):
        self.begin()
        with heard(self.char1) as seen:
            timed_actions.interrupt(self.char1)
        self.assertEqual(seen[self.char1], [melee.BROKEN_OFF])

    def test_rest_is_refused_while_attacking(self):
        self.char1.traits.fatigue.current = 50                     # tired enough to rest
        self.begin()
        with heard(self.char1) as seen:
            self.char1.start_resting()
        self.assertEqual(seen[self.char1], ["You are already attacking."])
        self.assertEqual(timed_actions.is_busy(self.char1).key, "attack")

    def test_another_action_is_refused_while_attacking(self):
        self.begin()
        with heard(self.char1) as seen:
            self.assertIsNone(timed_actions.start(self.char1, "work", 60, lambda *a: None))
        self.assertEqual(seen[self.char1], ["You are already attacking."])

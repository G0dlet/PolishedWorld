"""
tests/test_creature_turn_attack.py

A creature's attack (Dangerous Rooms Decomposition DR-T17; Combat Design
DR2, DR5, DR6, DR7 (3), HB1, SR3, CT7, DRD3, DRD7; BACKLOG *No line says
when a Hero Point is spent on* Glancing Blow):

- **TestTheAttackBegins** -- the warning's wait falls due and the wolf
  goes for its prey through `melee.begin`, the Initiative its own, the
  body met kept; a wolf attacked with an empty slot fights back at once,
  with no warning; one whose slot holds the warning keeps it (DR-T16); in
  a haven nothing begins.
- **TestTheFight** -- a whole fight on a moved clock with real exchanges:
  the opening, bites at the wolf's beat and not a character's, Evade's
  price on the wolf, the prey's parry with a club and a shield.
- **TestTheTurn** -- at each beat the wolf chooses again (DR5): it turns
  to one that stands when its target falls, goes on alone with the
  fallen, each bite a critical (HB1), passes over a fallen attacker, and
  stops at a statue; the prey dies; the wolf dies; the prey walks out and
  is bitten (SR3); out and back in, no second warning; a reload ends the
  fight and the server's look warns again (CT7); a fallen body bitten
  before another is not warned again, and a deleted body leaves those met.
- **TestADeath** -- a death ends what every creature knows of the body
  (Combat Design DR14; Combat Close-out CO-T6): the body that dies and
  walks back in is warned, as a stranger is; the body alone is dropped,
  from every creature that met it, and one that never met it is left as
  it was; `at_character_death` calls it once, and a fault is logged and
  never stalls the death.
- **TestTheGlancingLine** -- a Hero Point spent on *Glancing Blow* is told
  to the struck body alone, and only when one was spent; standing alone,
  with no *twist*, when the exchange's line was not said.
- **TestTheBodyAnswers** -- `next_target` on both kinds of body, a fault
  keeping the target, and `world/melee.py` importing no creature's turn
  (DRD3).

`_Prey`'s fixture: a wolf from the prototype in room1 with no hook, every
character puppeted; the slot's, the beat's and the look's `delay` patched
and each call fired by hand. `_Beat`'s rabbit lies in room1 too, unstamped,
and is no prey. A fight begun through `_engage` opens with the wolf's leap
(Dangerous Rooms DR-T22, tests/test_melee_leap.py); a test of the bite at
the first beat spends it first (`leap_spent`).

Red before green: against `5ef2cbf` the wait falls due and nothing begins
-- the fight stops at the warning.
TestADeath's red, against `90a4d32`: the body that died walks back in
and the wolf goes for it at once, with no line to the prey.

    evennia test --settings settings.py tests.test_creature_turn_attack
"""

import ast
import pathlib
from contextlib import contextmanager
from unittest import mock

from evennia.prototypes.spawner import spawn
from evennia.utils.create import create_object

from world import creature_turn, hero_points, melee, timed_actions, wounds
from tests.test_creature_turn_flight import TRACE
from tests.test_creature_turn_look import OBJECT
from tests.test_creature_turn_prey import LINE, _Prey
from tests.test_melee_beat import DIE, heard
from tests.test_melee_exchange import D100, DICE, FUMBLE_DIE
from tests.test_melee_lines import hit

ROOT = pathlib.Path(__file__).resolve().parent.parent
GLANCED = ("You twist at the last instant, and the bite that should have "
           "broken you only wounds.")
ALONE = "The bite that should have broken you only wounds."


class _Attack(_Prey):
    """char2 waits in room2; char1 walks in and is warned."""

    def setUp(self):
        super().setUp()
        self.char2.location = self.room2
        self.walk_in(self.char1)
        self.look()

    def wolf_slot_calls(self):
        """The slot's calls for the wolf: (seconds, callback, wolf, ..., marker)."""
        return self.flight_calls(self.wolf)

    def fall_due(self, die=5):
        """The warning's wait fired, the Initiative's die fixed."""
        with mock.patch(DIE, return_value=die):
            return self.fire_warning()

    def wolf_beats(self):
        """Every beat the fight set for the wolf: (seconds, _beat, wolf, marker)."""
        return [c.args for c in self.delay.call_args_list if c.args[2] is self.wolf]

    def first_beat(self):
        """The opening's call, from the slot: (seconds, callback, wolf, marker)."""
        calls = [c for c in self.wolf_slot_calls() if c[1] is melee._beat]
        self.assertTrue(calls, "no fight began")
        seconds, callback, wolf, marker = calls[-1]
        return seconds, marker

    @contextmanager
    def dice(self, d100=(), dice=(), where=12, fumble=()):
        with mock.patch(D100, side_effect=list(d100)), \
                mock.patch(DICE, side_effect=list(dice)), \
                mock.patch(DIE, return_value=where), \
                mock.patch(FUMBLE_DIE, side_effect=list(fumble)), \
                heard(self.char1, self.char2) as self.seen:
            yield

    def beat(self, marker, exchange=None, **dice):
        """One wolf beat; `exchange` replaces the exchange when given."""
        if exchange is None:
            with self.dice(**dice):
                melee._beat(self.wolf, marker)
            return None
        with mock.patch("world.melee.exchange", return_value=exchange) as spy, \
                self.dice(**dice):
            melee._beat(self.wolf, marker)
        return spy

    def fighting(self):
        """The wolf's fight with char1 begun; its marker."""
        self.assertIs(self.fall_due(), self.char1)
        return self.first_beat()[1]

    def leap_spent(self):
        """The opening's leap spent (DR-T22): the wolf's next act is the bite."""
        melee.intent_of(self.wolf).leap = False


class TestTheAttackBegins(_Attack):

    def test_the_wait_falls_due_and_the_wolf_goes_for_the_prey(self):
        self.assertIs(self.fall_due(), self.char1)
        intent = melee.intent_of(self.wolf)
        self.assertIsNotNone(intent)
        self.assertIs(intent.target, self.char1)
        self.assertEqual(self.seen[self.char1], ["The wolf goes for you."])

    def test_the_opening_is_the_wolfs_initiative(self):
        self.fall_due(die=5)
        seconds, marker = self.first_beat()
        with mock.patch(DIE, return_value=5):
            self.assertEqual(seconds, melee.opening_wait(self.wolf))
        self.assertIs(timed_actions.is_busy(self.wolf).marker, marker)

    def test_the_body_met_is_kept(self):
        self.fall_due()
        self.assertEqual(self.wolf.ndb.creature_met, [self.char1])

    def test_a_wolf_attacked_with_an_empty_slot_fights_back_at_once(self):
        timed_actions.claim(self.wolf, timed_actions.is_busy(self.wolf).marker)
        with mock.patch(DIE, return_value=5), heard(self.char1) as seen:
            melee.begin(self.char1, self.wolf)
        self.assertIs(melee.intent_of(self.wolf).target, self.char1)
        self.assertNotIn(LINE, seen[self.char1])
        self.assertIn("The wolf goes for you.", seen[self.char1])

    def test_a_walk_home_is_ended_and_the_wolf_fights_back(self):
        timed_actions.claim(self.wolf, timed_actions.is_busy(self.wolf).marker)
        self.wolf.home = self.room2
        self.wolf.home.tags.add("creature_spawn", category="room_flag")
        self.assertIsNotNone(creature_turn.arrived(self.wolf))     # premise
        with mock.patch(DIE, return_value=5):
            melee.begin(self.char1, self.wolf)
        self.assertIs(melee.intent_of(self.wolf).target, self.char1)

    def test_a_watching_wolf_keeps_its_warning_and_the_attacker_comes_first(self):
        self.walk_in(self.char2)
        with mock.patch(DIE, return_value=5):
            melee.begin(self.char2, self.wolf)
        self.assertEqual(timed_actions.is_busy(self.wolf).label,
                         creature_turn.WATCHING)
        self.assertIs(self.fall_due(), self.char2)
        self.assertIs(melee.intent_of(self.wolf).target, self.char2)

    def test_in_a_haven_nothing_begins(self):
        self.room1.db.is_haven = True
        self.assertIsNone(self.fall_due())
        self.assertIsNone(melee.intent_of(self.wolf))

    def test_a_haven_refuses_the_wolf_that_is_attacked(self):
        timed_actions.claim(self.wolf, timed_actions.is_busy(self.wolf).marker)
        self.room1.db.is_haven = True
        with mock.patch(DIE, return_value=5):
            melee.begin(self.char1, self.wolf)
        self.assertIsNone(melee.intent_of(self.wolf))


class TestTheFight(_Attack):
    """Real exchanges: the wolf's bite against char1, and char1's blows."""

    def test_a_miss_and_the_next_bite_at_the_wolfs_beat(self):
        self.char1.stats.dex.base = 18
        self.char1.stats.int.base = 18
        self.assertEqual(melee.pool_size(self.char1), 3)        # premise: 1.67 s
        marker = self.fighting()
        self.leap_spent()
        self.beat(marker, d100=(90, 90))
        self.assertEqual(self.seen[self.char1], ["The wolf bites at you and misses."])
        seconds, callback, wolf, again = self.wolf_beats()[-1]
        self.assertEqual((callback, again), (melee._beat, marker))
        self.assertEqual(seconds, melee.ROUND_SECONDS / 2)       # its own pool

    def test_evades_price_puts_the_wolfs_bite_later(self):
        marker = self.fighting()
        with mock.patch(DIE, return_value=5):
            melee.begin(self.char1, self.wolf)
        with mock.patch(D100, side_effect=[10, 20]):            # struck, and evaded
            record = melee.exchange(self.char1, self.wolf)
        self.assertEqual(record.defence, melee.EVADE)           # premise
        until = self.wolf.ndb.melee_hold_until
        self.assertIsNotNone(until)
        spy = self.beat(marker, exchange=None, d100=())
        self.assertIsNone(spy)
        seconds, callback, wolf, again = self.wolf_beats()[-1]
        self.assertAlmostEqual(seconds, until - self.now)

    def test_the_prey_parries_with_a_club_and_a_shield(self):
        self.hold(self.char1, "club")
        self.hold(self.char1, "target_shield", hand="left")
        marker = self.fighting()
        self.leap_spent()
        self.beat(marker, d100=(30, 20), dice=(4,))
        self.assertEqual(self.seen[self.char1][0],
                         "You catch the wolf's bite and turn it aside.")


class TestTheTurn(_Attack):

    def setUp(self):
        super().setUp()
        self.marker = self.fighting()

    def test_the_prey_falls_and_the_wolf_turns_to_one_that_stands(self):
        self.leap_spent()
        self.walk_in(self.char2)
        self.char1.db.collapsed = True
        spy = self.beat(self.marker, exchange=melee.Exchange(**_quiet()))
        spy.assert_called_once_with(self.wolf, self.char2)
        self.assertIs(melee.intent_of(self.wolf).target, self.char2)
        self.assertEqual(self.seen[self.char2][0],
                         f"The wolf leaves {self.char1.name_in_sentence(self.char2)} "
                         "and goes for you.")

    def test_alone_with_the_fallen_it_goes_on(self):
        self.char1.db.collapsed = True
        spy = self.beat(self.marker, exchange=melee.Exchange(**_quiet()))
        spy.assert_called_once_with(self.wolf, self.char1)

    def test_each_bite_on_the_fallen_is_a_critical(self):
        self.char1.db.collapsed = True
        records, real = [], melee.exchange

        def keep(attacker, defender):
            records.append(real(attacker, defender))
            return records[-1]

        with mock.patch("world.melee.exchange", side_effect=keep), \
                self.dice(d100=(90,) * 6, dice=(1,) * 4, where=12):
            melee._beat(self.wolf, self.marker)
        self.assertEqual(len(records), 1)
        self.assertEqual((records[0].defence, records[0].hit, records[0].levels),
                         (melee.HELPLESS, True, 2))

    def test_a_fallen_attacker_does_not_come_before_one_that_stands(self):
        with mock.patch(DIE, return_value=5):
            melee.begin(self.char1, self.wolf)
        self.walk_in(self.char2)
        self.char1.db.collapsed = True
        self.assertEqual(melee.attackers_of(self.wolf), [self.char1])  # premise
        self.assertIs(creature_turn.choose_prey(self.wolf), self.char2)

    def test_a_statue_ends_the_fight_and_the_room_looks(self):
        with self.statue(self.char1):
            spy = self.beat(self.marker, exchange=melee.Exchange(**_quiet()))
        spy.assert_not_called()
        self.assertIsNone(timed_actions.is_busy(self.wolf))
        self.assertEqual(self.seen[self.char1], ["The wolf stops fighting."])
        self.assertEqual(len(self.look_calls(self.room1)), 2)

    def test_the_prey_dies_and_the_intent_is_gone(self):
        self.leap_spent()
        record = melee.Exchange(**{**_quiet(), "hit": True, "outcome": {"dies": True}})
        self.beat(self.marker, exchange=record)
        self.assertIsNone(melee.intent_of(self.wolf))
        self.assertIsNone(timed_actions.is_busy(self.wolf))
        self.assertEqual(len(self.look_calls(self.room1)), 2)

    def test_the_wolf_dies_and_its_beat_does_nothing(self):
        with mock.patch(DIE, return_value=5):
            char_marker = melee.begin(self.char1, self.wolf)
        self.wolf.delete()
        spy = self.beat(self.marker, exchange=melee.Exchange(**_quiet()))
        spy.assert_not_called()
        with heard(self.char1) as seen, mock.patch(DIE, return_value=1):
            melee._beat(self.char1, char_marker)
        self.assertEqual(seen[self.char1][0], melee.GONE)

    def test_the_prey_walks_out_and_is_bitten(self):
        exit_ = self.room1.exits[0]
        with mock.patch("world.melee.exchange", return_value=melee.Exchange(**_quiet())) \
                as spy, self.dice():
            self.char1.move_to(exit_.destination, move_type="traverse", exit_obj=exit_)
        spy.assert_called_once_with(self.wolf, self.char1)
        self.assertIs(self.char1.location, self.room2)

    def test_out_and_back_in_and_no_second_warning(self):
        self.char1.move_to(self.room2, quiet=True)
        self.beat(self.marker, exchange=melee.Exchange(**_quiet()))
        self.assertIsNone(timed_actions.is_busy(self.wolf))     # GONE
        with mock.patch(DIE, return_value=5):
            self.walk_in(self.char1)
            self.look()
        self.assertNotIn(LINE, self.seen[self.char1])
        self.assertIs(melee.intent_of(self.wolf).target, self.char1)

    def test_a_fallen_body_fought_before_is_not_warned_again(self):
        # DR-T17's in-game check: char1 falls, the wolf turns to char2 and
        # kills it; alone with char1 it bites on, with no second warning.
        self.leap_spent()
        self.walk_in(self.char2)
        self.char1.db.collapsed = True
        self.beat(self.marker, exchange=melee.Exchange(**_quiet()))
        self.assertIs(melee.intent_of(self.wolf).target, self.char2)   # premise
        record = melee.Exchange(**{**_quiet(), "hit": True, "outcome": {"dies": True}})
        self.beat(self.marker, exchange=record)
        self.char2.move_to(self.room2, quiet=True, move_hooks=False)   # its body taken
        with mock.patch(DIE, return_value=5):
            self.look()
        self.assertEqual(self.seen[self.char1], ["The wolf goes for you."])
        self.assertIs(melee.intent_of(self.wolf).target, self.char1)

    def test_a_deleted_body_is_dropped_from_those_met(self):
        stone = create_object(OBJECT, key="stone", location=self.room2)
        creature_turn._remember(self.wolf, stone)
        stone.delete()
        creature_turn._remember(self.wolf, self.char2)
        self.assertEqual(self.wolf.ndb.creature_met, [self.char1, self.char2])

    def test_a_reload_ends_the_fight_and_the_servers_look_warns_again(self):
        for body in (self.wolf, self.char1):
            body.nattributes.clear()
        self.assertIsNone(melee.intent_of(self.wolf))           # premise: CT7
        self.room1.ndb.creature_look_pending = None
        creature_turn.at_start()
        with heard(self.char1) as seen:
            self.fire_look(self.room1)
        self.assertEqual(seen[self.char1], [LINE])
        self.assertEqual(timed_actions.is_busy(self.wolf).label, creature_turn.WATCHING)


class TestADeath(_Attack):
    """DR14 (CO-T6): char1 fights the wolf, dies and comes back for its corpse."""

    def setUp(self):
        super().setUp()
        self.marker = self.fighting()
        self.char1.db.respawn_location = self.room2

    def die(self):
        """char1's real death; the wolf's next beat finds it gone."""
        self.char1.at_character_death(killer=self.wolf)
        self.assertIs(self.char1.location, self.room2)                 # premise
        self.beat(self.marker, exchange=melee.Exchange(**_quiet()))
        self.assertIsNone(timed_actions.is_busy(self.wolf))            # GONE

    def other_wolf(self, met):
        """A second wolf in room2 that has met `met` (or nobody: None)."""
        wolf = spawn("wolf")[0]
        self.addCleanup(lambda: wolf.pk and wolf.delete())
        wolf.location = self.room2
        wolf.ndb.creature_met = met
        return wolf

    def test_the_body_that_died_is_warned_when_it_comes_back(self):
        self.die()
        with mock.patch(DIE, return_value=5):
            self.walk_in(self.char1)
            self.look()
        self.assertEqual(self.seen[self.char1], [LINE])
        self.assertIsNone(melee.intent_of(self.wolf))
        self.assertEqual(timed_actions.is_busy(self.wolf).label, creature_turn.WATCHING)

    def test_the_body_alone_is_dropped(self):
        creature_turn._remember(self.wolf, self.char2)
        self.assertEqual(creature_turn.died(self.char1), [self.wolf])
        self.assertEqual(self.wolf.ndb.creature_met, [self.char2])

    def test_every_creature_that_met_it_forgets_it(self):
        other = self.other_wolf([self.char2, self.char1])
        forgot = creature_turn.died(self.char1)
        self.assertCountEqual(forgot, [self.wolf, other])
        self.assertEqual(self.wolf.ndb.creature_met, [])
        self.assertEqual(other.ndb.creature_met, [self.char2])

    def test_a_creature_that_never_met_it_is_left_as_it_was(self):
        nobody = self.other_wolf(None)
        another = self.other_wolf([self.char2])
        self.assertEqual(creature_turn.died(self.char1), [self.wolf])
        self.assertIsNone(nobody.ndb.creature_met)
        self.assertEqual(another.ndb.creature_met, [self.char2])

    def test_the_death_calls_it_once_with_the_body(self):
        with mock.patch("world.creature_turn.died") as spy:
            self.char1.at_character_death(killer=self.wolf)
        spy.assert_called_once_with(self.char1)

    def test_a_fault_is_logged_and_nothing_raises(self):
        with mock.patch("world.creature_turn.search_tag", side_effect=RuntimeError), \
                mock.patch(TRACE) as trace:
            self.assertEqual(creature_turn.died(self.char1), [])
        trace.assert_called_once()
        self.assertEqual(self.wolf.ndb.creature_met, [self.char1])

    def test_a_fault_never_stalls_the_death(self):
        with mock.patch("world.creature_turn.died", side_effect=RuntimeError), \
                mock.patch("typeclasses.characters.logger.log_trace") as trace:
            self.char1.at_character_death(killer=self.wolf)
        self.assertIs(self.char1.location, self.room2)
        self.assertTrue(any("could not forget" in str(c.args[0]) for c in trace.call_args_list))


class TestTheGlancingLine(_Attack):
    """`_say` as the wolf's bite lands on char1, char2 standing by."""

    def setUp(self):
        super().setUp()
        self.walk_in(self.char2)
        self.bite = self.wolf.fighting_with().main

    def say(self, glancing):
        rec = hit(weapon=self.bite, rolled=8, through=8, outcome={"dies": False, "wounds": [{
            "location": "chest", "level": "serious", "test": None, "state": None,
            "unconscious": False, "minutes": None, "clock": False, "dies": False,
            "glancing": glancing}]})
        with heard(self.char1, self.char2) as seen:
            melee._say(self.wolf, self.char1, rec, self.room1)
        return seen

    def test_a_point_spent_is_told_to_the_struck_body_alone(self):
        seen = self.say(True)
        self.assertEqual(seen[self.char1], ["The wolf bites you, and the bite goes deep.",
                                            GLANCED])
        self.assertNotIn(GLANCED, seen[self.char2])
        self.assertEqual(len(seen[self.char2]), 1)

    def test_a_spoken_blow_takes_the_line_alone(self):
        rec = hit(weapon=self.bite, rolled=8, through=8, outcome={"dies": False, "wounds": [{
            "location": "chest", "level": "serious", "test": None, "state": None,
            "unconscious": True, "minutes": None, "clock": False, "dies": False,
            "glancing": True}]})
        with heard(self.char1, self.char2) as seen:
            melee._say(self.wolf, self.char1, rec, self.room1)
        self.assertEqual((seen[self.char1], seen[self.char2]), ([ALONE], []))

    def test_no_point_spent_and_no_line(self):
        seen = self.say(False)
        self.assertEqual(seen[self.char1], ["The wolf bites you, and the bite goes deep."])

    def test_a_real_bite_that_knocks_out_says_the_line_alone(self):
        self.char1.db.hero_points = 1
        head = wounds.maxima_of(self.char1)["head"]
        self.char1.db.body_damage = {"head": head}                # a Serious Wound
        self.assertLessEqual(head, 8)                           # premise: 8 makes it Major
        marker = self.fighting()
        self.leap_spent()
        with self.dice(d100=(30, 95, 90, 90), dice=(8,), where=20):
            melee._beat(self.wolf, marker)
        self.assertEqual(hero_points.points(self.char1), 0)
        lines = [line for line in self.seen[self.char1] if line]
        self.assertEqual(lines, ["The pain closes over you, and the world goes dark.", ALONE])


class TestTheBodyAnswers(_Attack):

    def test_a_character_keeps_its_target(self):
        self.assertIs(self.char1.next_target(self.wolf), self.wolf)

    def test_a_creature_chooses_again_with_its_target_kept(self):
        self.walk_in(self.char2)
        self.assertIs(self.wolf.next_target(self.char1), self.char1)
        self.char1.db.collapsed = True
        self.assertIs(self.wolf.next_target(self.char1), self.char2)

    def test_nobody_left_is_none(self):
        self.char1.move_to(self.room2, quiet=True)
        self.assertIsNone(self.wolf.next_target(self.char1))

    def test_a_fault_keeps_the_target(self):
        with mock.patch("world.creature_turn.choose_prey",
                        side_effect=RuntimeError("boom")), \
                mock.patch(TRACE) as trace:
            self.assertIs(self.wolf.next_target(self.char1), self.char1)
        trace.assert_called_once()

    def test_the_fight_imports_no_creatures_turn(self):
        tree = ast.parse((ROOT / "world" / "melee.py").read_text())
        found = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                found += [a.name for a in node.names if "creature_turn" in a.name]
            elif isinstance(node, ast.ImportFrom):
                found += [a.name for a in node.names
                          if "creature_turn" in (node.module or "") or a.name == "creature_turn"]
        self.assertEqual(found, [])


def _quiet():
    """An exchange's fields, every one quiet: a miss with no outcome."""
    return dict(
        style=None, weapon=None, defence=melee.EVADE, parry=None,
        modifiers=melee.Modifiers(0, 0, False), attack=None, defended=None,
        winner=None, levels=0, hit=False, location=None, rolled=0, parried=0,
        armour=0, through=0, outcome=None, attacker_improved=None,
        defender_improved=None)

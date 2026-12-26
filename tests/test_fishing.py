"""
`fish`, `strike`, `reel` and `slack` at a feeding ground (Fishing
Decomposition, Tasks FI-T14 to FI-T16; FID9, FID12, FQ2, FQ7, FQ8, Fishing
Design FP4 and G2).

The wait is a chain of beats in the timed-action slot, eight real seconds
apart, at most eight of them. From the second one a fish may come: a species
is drawn and tested once, and the sign says how it went, a take or a nibble.
A sign stands for its own beat, which is the window `strike` reads. A strike
on a take takes the fish from the stock and hooks it. Then it is played, a
round a beat: it runs or rests, and `reel` or `slack` answers.
The worm goes on the hook at the cast, and is gone whatever comes of it.

WHAT EACH CLASS PUTS PRESSURE ON
--------------------------------
* TestRefused -- a reason for each thing that is missing, in one order: the
  body, the ground (FIM33), the line (FIM34), a broken line (FIM69), the bait
  (FIM35), the slot. A refusal leaves the slot empty and the room unaware.
* TestTheCast -- the slot is taken under its key and label (FIM36), the first
  beat is set eight seconds off, the room hears the cast, and one worm leaves
  the pack (FIM86), but none for a cast that was refused (FIM87).
* TestTheBeats -- one line a beat to the angler alone, eight beats and an
  end, and no fish on the first.
* TestTheSign -- a made test is a take and a failed one a nibble (FIM72), the
  test's skill and modifier, an empty ground has none (FIM73), and the sign
  lies for its own beat (FIM74) where `sign_of` reads it.
* TestTheWords -- the same sign in two wordings by the skill (FIM70).
* TestCutShort -- a move, `stop`, a reload and a log-out; what is dropped
  during the wait ends it (FIM71); a beat of a cast that is over does nothing
  (FIM37), and neither is its sign read (FIM75).
* TestWhatACastSpends -- one worm and no more, however it ends (FIM88),
  nothing of the line or the stock, and one line in the log (FIM98).
* TestStrikeRefused -- the body, no line out, a quiet beat (FIM40), a strike
  after the window (FIM41), and what was put down since the sign (FIM84).
* TestStrikeOnATake -- one fish from the stock at the strike (FIM38), no second
  worm (FIM88), the catch that is kept, a slot of its own that the wait's last beat
  leaves alone (FIM79), a second strike (FIM85), what the room reads, a heavy
  fish, the line that is out (FIM95) and its wear (FIM96).
* TestStrikeOnANibble -- the cast, and neither the stock nor a second worm.
* TestTheLastFish -- two anglers, one fish: the second hooks nothing (FIM80).
* TestTheLesson -- a hooked fish teaches (FIM81), and nothing else does
  (FIM82). The label, FIM83, is tests/test_improvement_engine.py's.
* TestARound -- the opposed test, what it lets the angler read (FIM91), and a
  fumble, which costs the line (FIM43).
* TestTheAnswers -- `reel` and `slack` on a rest and on a run (FIM44, FIM92),
  silence is `slack` (FIM93), one answer a round (FIM94), the last round.
* TestPlayRefused -- no line out, no fish on it, the body.
* TestTheLanding -- the fish in the hands, its harm (FIM45), the words, the
  room's line (FIM97), a full pack, a worn line, a fault (FIM99).
* TestTheFishIsLost -- a move, `stop`, the line put down, a log-out; the stock
  is as the strike left it (FIM42).
* TestThePlayIsLogged -- one line a cast: the four fields (FIM46), or what was
  spent.
* TestTheCommands -- in the character's set, and no other command's name.

The beats are called by hand: both `delay`s are mocked, so no reactor runs.
Expected words and numbers are typed by hand, never imported. No `subTest`: a
loop gathers its faults in a list (see tests/test_fishing_draw.py).

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_fishing
"""

from unittest import mock

from evennia.prototypes.spawner import spawn
from evennia.utils.test_resources import EvenniaCommandTest

from commands.default_cmdsets import CharacterCmdSet
from commands.fight_commands import CmdStop
from commands.fishing_commands import CmdFish, CmdReel, CmdSlack, CmdStrike
from commands.work_commands import CmdWork
from world import fishing, timed_actions

from tests.names_fixture import describe
from tests.test_activity_log import ActivityLogMixin
from tests.test_work_command import captured_messages

CLOCK = "typeclasses.resources.get_absolute_gametime"

NO_GROUND = "There is no feeding ground here. Look for one along the shore."
NO_LINE = "You have no line to fish with."
WORN = "Your hand line is worn through. A length of twine would mend it."
NO_BAIT = "You have nothing to bait the hook with."

CAST = "You bait the hook and throw the line out over the edge."
QUIET = {
    "The swell lifts the line and lets it down again.",
    "A wave runs up, breaks and draws back hissing.",
    "The twine is wet and cold between your fingers.",
    "You take in a little slack and let it out again.",
    "Salt stings in a crack in your thumb.",
    "Nothing yet. You shift your weight and wait.",
}
EITHER = "Something stirs on the line."
NIBBLE = "The line trembles twice against your finger and lies still."
TAKE = "The line draws tight and slides away to one side."
LET_GO = "The line goes slack. Whatever it was has taken the worm, and you draw in a bare hook."
NOTHING = "Nothing takes. You draw in the line, and the hook is bare."
EMPTY = "Nothing takes. You draw in the line, and the hook is bare. Nothing is stirring here for now."
STOPPED = "You draw in your line. The worm has come off the hook."

NOT_OUT = "You have no line in the water."
STILL = "Nothing pulls at the line. You leave it where it is."
HOOKED = "You strike, and the line comes alive in your hands."
HOOKED_ROOM = "A weathered woman jerks back on a line, and it draws tight."
BARE = "You strike, and the line comes in light. The hook is bare."
TOO_FEW = "You strike, and the line comes in light. The hook is bare. Nothing is stirring here for now."
ON_ALREADY = "You already have a fish on the hook."
AWAY = "The line jerks once and goes light. The fish is gone."

MADE = {"success": True, "result": "success", "roll": 10}
FAILED = {"success": False, "result": "failure", "roll": 90}

HEAVY = "You strike, and the line comes alive in your hands. It is a heavy one."
RUNS = "The fish runs, and the twine burns out between your fingers."
RESTS = "The pull eases, and the fish hangs still on the line."
MOVES = "The line shivers in your hands."
SPENT = "The fish has no strength left to run. It hangs still on the line."
GAINED = "You draw in line, hand over hand, and it comes closer."
HELD = "You haul against it. The line holds, but it goes hard with the fish."
PARTED = "You haul against it, and the line parts. The fish is gone, and your hand line with it."
LET_RUN = "You let the line run. It hisses out, and slows."
LOOSE = "The line hangs loose, and the hook comes away. The fish is gone."
SNAGGED = "The fish bores down deep. The line snags on the bottom and parts, and your hand line is lost."
ANSWERED = "You have answered it. Wait and feel what it does next."
NO_FISH = "There is no fish on your line."
LANDED = "You lift a cod over the edge. It is a fair size, with a decent meal on it."
LANDED_LARGE = "You lift a cod over the edge. It is a large one, with as much meat on it as a rabbit."
LANDED_ROOM = "A weathered woman lifts a cod over the edge, a large one."
FAULT = "You reach for the fish, but something goes wrong and you come away empty-handed."

# The opposed test of a round, as `skillcheck.opposed_check` gives it.
WON = {"winner": "attacker", "attacker": MADE, "defender": FAILED, "excess": 0}
BEATEN = {"winner": "defender", "attacker": FAILED, "defender": MADE, "excess": 0}
NEITHER = {"winner": "stalemate", "attacker": FAILED, "defender": FAILED, "excess": 0}
FUMBLED = {
    "winner": "stalemate", "attacker": {"success": False, "result": "fumble", "roll": 99},
    "defender": FAILED, "excess": 0,
}


def caught(siz=3, species="cod"):
    """A catch as `fishing.measure` gives it. A cod lasts two rounds."""
    return {"species": species, "length_cm": 46, "weight_kg": 0.97, "siz": siz}


class FishingBase(ActivityLogMixin, EvenniaCommandTest):
    """char1 at a ground with a line and a worm; char2 stands by."""

    character_typeclass = "typeclasses.characters.Character"
    room_typeclass = "typeclasses.rooms.Room"

    def setUp(self):
        super().setUp()
        describe(self.char1, self.char2)
        self.patch(CLOCK, return_value=1_000_000)
        self.first = self.patch("world.timed_actions.delay")
        self.later = self.patch("world.fishing.delay")
        self.patch("world.fishing.get_season", return_value="winter")
        self.patch("world.fishing.get_time_of_day", return_value="day")
        self.patch("world.fishing.get_current_weather", return_value="clear")
        self.check = self.patch("world.fishing.skill_check", return_value=MADE)
        # Any species at 30 cm is light enough for the line.
        self.patch("world.fishing.draw_length", return_value=30)
        self.fought = self.patch("world.fishing.opposed_check", return_value=WON)
        # 0.99 is no fish and 0.0 is one, on any beat that may have one. With a
        # fish on, 0.99 is a rest and 0.0 a run.
        self.chance = self.patch("world.fishing.random.random", return_value=0.99)
        self.ground = self.lay("fishing_ground", self.room1)
        self.line = self.lay("hand_line", self.char1)
        self.worm = self.lay("worms", self.char1)
        self.skilled(20)

    def patch(self, target, **kwargs):
        patcher = mock.patch(target, **kwargs)
        self.addCleanup(patcher.stop)
        return patcher.start()

    def lay(self, prototype, where):
        obj = spawn(prototype)[0]
        obj.move_to(where, quiet=True, move_hooks=False)
        return obj

    def skilled(self, value, char=None):
        trait = (char or self.char1).skills.get("fishing")
        trait.base = value
        trait.current = value

    def fish(self, char=None):
        """Cast through the command; return what the angler read."""
        return self.call(CmdFish(), "", caller=char or self.char1)

    def strike(self, char=None):
        """
        Strike through the command; return all the angler read, in order. Not
        by `call`, which joins what is read to one string and takes `msg` over.
        """
        return self.does(CmdStrike(), char)

    def does(self, command, char=None):
        command.caller = char or self.char1
        with captured_messages(command.caller) as seen:
            command.func()
        return seen

    def played(self, char):
        """char2 has no session here, and an unplayed body holds no slot."""
        patcher = mock.patch.object(type(char), "may_hold_slot", return_value=True)
        patcher.start()
        self.addCleanup(patcher.stop)

    def worms(self, char=None):
        return [o for o in (char or self.char1).contents if o.tags.has("worms", category="bait")]

    def marker(self, char=None):
        record = timed_actions.is_busy(char or self.char1)
        return record.marker if record else None

    def beat(self, marker=None):
        """One beat, as the reactor would call it; what the angler read."""
        with captured_messages(self.char1) as seen:
            fishing._beat(self.char1, marker or self.marker())
        return seen

    def fish_comes(self, outcome, skill=20):
        """Cast, pass the first beat, and have a fish come on the second."""
        self.skilled(skill)
        self.fish()
        self.beat()
        self.check.return_value = outcome
        self.chance.return_value = 0.0
        seen = self.beat()
        self.chance.return_value = 0.99
        return seen


class TestRefused(FishingBase):
    def refused(self, line):
        with captured_messages(self.char2) as room:
            out = self.fish()
        self.assertEqual(out, line)
        self.assertIsNone(self.marker())
        self.assertEqual(room, [])
        self.first.assert_not_called()

    def test_no_ground(self):
        self.ground.move_to(self.room2, quiet=True, move_hooks=False)
        self.refused(NO_GROUND)

    def test_another_node_is_no_ground(self):
        self.ground.delete()
        self.lay("rotting_log", self.room1)
        self.refused(NO_GROUND)

    def test_no_line(self):
        self.line.delete()
        self.refused(NO_LINE)

    def test_a_line_on_the_ground_is_not_carried(self):
        self.line.move_to(self.room1, quiet=True, move_hooks=False)
        self.refused(NO_LINE)

    def test_a_broken_line(self):
        self.line.condition = 0
        self.refused(WORN)

    def test_a_whole_line_is_found_behind_a_broken_one(self):
        self.line.condition = 0
        self.lay("hand_line", self.char1)
        self.assertIn(CAST, self.fish())

    def test_no_bait(self):
        self.worm.delete()
        self.refused(NO_BAIT)

    def test_the_order(self):
        # Everything is wrong; each is put right in turn.
        self.ground.move_to(self.room2, quiet=True, move_hooks=False)
        self.line.condition = 0
        self.worm.move_to(self.room2, quiet=True, move_hooks=False)
        self.refused(NO_GROUND)
        self.ground.move_to(self.room1, quiet=True, move_hooks=False)
        self.refused(WORN)
        self.line.condition = 100
        self.refused(NO_BAIT)

    def test_a_collapsed_body(self):
        self.ground.delete()
        self.char1.db.collapsed = True
        self.assertIn("Your hands will not obey you.", self.fish())
        self.assertNotEqual(timed_actions.is_busy(self.char1).key, "fish")

    def test_a_body_bleeding_too_fast(self):
        with mock.patch("world.wounds.out_of_the_fight", return_value=True):
            self.refused("You are bleeding too fast for that.")

    def test_a_second_cast(self):
        # The last worm is on the hook, and the answer is still the slot's.
        self.fish()
        self.assertEqual(self.worms(), [])
        marker = self.marker()
        self.assertEqual(self.fish(), "You are already fishing.")
        self.assertIs(self.marker(), marker)

    def test_another_action_under_way(self):
        timed_actions.start(self.char1, "work", 5, lambda *a: None, label="working")
        self.assertEqual(self.fish(), "You are already working.")
        self.assertEqual(timed_actions.is_busy(self.char1).key, "work")
        self.assertEqual(self.worms(), [self.worm])


class TestTheCast(FishingBase):
    def test_the_slot_is_taken(self):
        self.fish()
        record = timed_actions.is_busy(self.char1)
        self.assertIsNotNone(record)
        self.assertEqual((record.key, record.label), ("fish", "fishing"))

    def test_the_first_beat_is_eight_seconds_off(self):
        self.fish()
        self.first.assert_called_once_with(8, fishing._beat, self.char1, self.marker())

    def test_the_angler_and_the_room(self):
        with captured_messages(self.char2) as room:
            out = self.fish()
        self.assertEqual(out, CAST)
        self.assertEqual(len(room), 1)
        self.assertIn("A weathered woman casts a line out over the water.", room[0])

    def test_one_worm_leaves_the_pack(self):
        self.lay("worms", self.char1)
        self.fish()
        self.assertEqual(len(self.worms()), 1)


class TestTheBeats(FishingBase):
    def test_eight_quiet_beats_and_an_end(self):
        self.fish()
        faults, last = [], None
        with captured_messages(self.char2) as room:
            for number in range(1, 9):
                seen = self.beat()
                if len(seen) != 1 or seen[0] not in QUIET or seen[0] == last:
                    faults.append((number, seen))
                last = seen[0] if seen else None
            self.assertEqual(faults, [])
            self.assertEqual(self.beat(), [NOTHING])
        self.assertIsNone(self.marker())
        self.assertEqual(room, [])
        self.assertEqual(self.later.call_count, 8)

    def test_each_beat_sets_the_next(self):
        self.fish()
        self.beat()
        self.later.assert_called_once_with(8, fishing._beat, self.char1, self.marker())

    def test_every_quiet_line_is_said(self):
        said = set()
        for _ in range(60):
            self.lay("worms", self.char1)
            self.fish()
            said.update(self.beat())
            timed_actions.interrupt(self.char1)
        self.assertEqual(said, QUIET)

    def test_no_fish_on_the_first_beat(self):
        self.chance.return_value = 0.0
        self.fish()
        self.assertIn(self.beat()[0], QUIET)
        self.check.assert_not_called()

    def test_a_fish_comes_on_one_beat_in_three(self):
        self.fish()
        self.beat()
        self.chance.return_value = 0.34
        self.beat()
        self.check.assert_not_called()
        self.chance.return_value = 0.33
        self.beat()
        self.check.assert_called_once()

    def test_a_sign_on_the_last_beat_has_its_window(self):
        self.fish()
        for _ in range(7):
            self.beat()
        self.chance.return_value = 0.0
        self.assertEqual(self.beat(), [EITHER])
        self.assertIsNotNone(fishing.sign_of(self.char1))
        self.assertEqual(self.beat(), [LET_GO])
        self.assertIsNone(self.marker())


class TestTheSign(FishingBase):
    def test_a_made_test_is_a_take(self):
        self.fish_comes(MADE)
        sign = fishing.sign_of(self.char1)
        self.assertEqual(sign.kind, "take")
        self.assertIs(sign.bite, MADE)
        self.assertIn(sign.species, ("cod", "flounder", "pollack"))

    def test_a_failed_test_is_a_nibble(self):
        self.fish_comes(FAILED)
        self.assertEqual(fishing.sign_of(self.char1).kind, "nibble")
        self.assertIs(fishing.sign_of(self.char1).bite, FAILED)

    def test_the_draw_and_the_test_read_the_world_and_the_angler(self):
        with mock.patch("world.fishing.draw", return_value="cod") as draw, \
                mock.patch.object(type(self.char1), "physical_modifier", return_value=-20):
            self.fish_comes(MADE, skill=35)
        draw.assert_called_once_with("salt", "winter", 35)
        # A cod likes a worm, +10, and minds no hour or weather.
        self.check.assert_called_once_with(35, -10)

    def test_the_hour_and_the_weather_are_read(self):
        self.patch("world.fishing.get_time_of_day", return_value="dusk")
        with mock.patch("world.fishing.draw", return_value="flounder"):
            self.fish_comes(MADE, skill=35)
        self.check.assert_called_once_with(35, 30)

    def test_after_a_nibble_the_wait_goes_on(self):
        self.fish_comes(FAILED)
        marker = self.marker()
        self.assertIn(self.beat()[0], QUIET)
        self.assertIs(self.marker(), marker)
        self.assertIsNone(fishing.sign_of(self.char1))

    def test_after_a_take_the_wait_is_over(self):
        self.fish_comes(MADE)
        set_before = self.later.call_count
        self.assertEqual(self.beat(), [LET_GO])
        self.assertIsNone(self.marker())
        self.assertIsNone(fishing.sign_of(self.char1))
        self.assertEqual(self.later.call_count, set_before)

    def test_an_empty_ground_has_no_sign_and_says_so_at_the_end(self):
        self.ground.available = 0
        self.chance.return_value = 0.0
        self.fish()
        seen = [self.beat() for _ in range(9)]
        self.assertEqual([s for s in seen[:8] if s[0] not in QUIET], [])
        self.assertEqual(seen[8], [EMPTY])
        self.check.assert_not_called()

    def test_no_species_is_a_quiet_beat(self):
        with mock.patch("world.fishing.draw", return_value=None):
            self.assertIn(self.fish_comes(MADE)[0], QUIET)
        self.assertIsNone(fishing.sign_of(self.char1))

    def test_no_sign_without_a_cast(self):
        self.assertIsNone(fishing.sign_of(self.char1))


class TestTheWords(FishingBase):
    def setUp(self):
        super().setUp()
        self.lay("worms", self.char1)

    def test_a_novice_reads_one_line_for_both(self):
        self.assertEqual(self.fish_comes(MADE, skill=39), [EITHER])
        timed_actions.interrupt(self.char1)
        self.assertEqual(self.fish_comes(FAILED, skill=39), [EITHER])

    def test_a_skilled_angler_tells_them_apart(self):
        self.assertEqual(self.fish_comes(MADE, skill=40), [TAKE])
        timed_actions.interrupt(self.char1)
        self.assertEqual(self.fish_comes(FAILED, skill=40), [NIBBLE])


class TestCutShort(FishingBase):
    def test_a_move(self):
        self.fish()
        marker = self.marker()
        with captured_messages(self.char1) as seen:
            self.char1.move_to(self.room2, quiet=True)
        self.assertIn(STOPPED, seen)
        self.assertIsNone(self.marker())
        self.assertEqual(self.beat(marker), [])
        self.later.assert_not_called()

    def test_stop(self):
        self.fish()
        self.assertEqual(self.call(CmdStop(), "", caller=self.char1), STOPPED)
        self.assertIsNone(self.marker())

    def test_a_reload_leaves_nothing(self):
        # What a reload does: every ndb is gone. Nothing may be in the db.
        self.lay("worms", self.char1)
        self.fish_comes(MADE)
        marker = self.marker()
        self.assertEqual(
            [a.key for a in self.char1.attributes.all() if "fish" in a.key], [])
        self.char1.nattributes.clear()
        self.assertIsNone(fishing.sign_of(self.char1))
        self.assertEqual(self.beat(marker), [])
        self.assertIn(CAST, self.fish())

    def test_a_log_out(self):
        self.fish()
        with mock.patch.object(type(self.char1), "may_hold_slot", return_value=False):
            self.assertEqual(self.beat(), [])
        self.assertIsNone(self.marker())
        self.later.assert_not_called()

    def test_a_beat_of_an_old_cast_leaves_the_new_one_alone(self):
        self.lay("worms", self.char1)
        self.fish()
        old = self.marker()
        timed_actions.interrupt(self.char1)
        self.fish()
        new = self.marker()
        self.assertEqual(self.beat(old), [])
        self.assertIs(self.marker(), new)
        self.later.assert_not_called()

    def test_an_old_casts_sign_is_not_read(self):
        self.fish_comes(MADE)
        timed_actions.interrupt(self.char1)
        self.assertIsNone(fishing.sign_of(self.char1))
        timed_actions.start(self.char1, "work", 5, lambda *a: None, label="working")
        self.assertIsNone(fishing.sign_of(self.char1))

    def test_what_is_put_down_ends_the_wait(self):
        self.fish()
        self.line.move_to(self.room1, quiet=True, move_hooks=False)
        self.assertEqual(self.beat(), [NO_LINE])
        self.assertIsNone(self.marker())

    def test_the_wait_asks_for_no_second_worm(self):
        # And the bait is the hook's: a cod likes a worm, +10, with none left.
        with mock.patch("world.fishing.draw", return_value="cod"):
            self.assertEqual(self.fish_comes(FAILED, skill=35), [EITHER])
        self.assertEqual(self.worms(), [])
        self.check.assert_called_once_with(35, 10)
        self.assertIn(self.beat()[0], QUIET)

    def test_a_move_without_hooks_ends_the_wait(self):
        self.fish()
        self.char1.move_to(self.room2, quiet=True, move_hooks=False)
        self.assertEqual(self.beat(), [NO_GROUND])
        self.assertIsNone(self.marker())


class TestWhatACastSpends(FishingBase):
    def ends(self):
        """Every end of a cast but a hooked fish: its name and how it comes."""
        def quiet():
            self.fish()
            for _ in range(9):
                self.beat()

        def let_go():
            self.fish_comes(MADE)
            self.beat()

        def let_be():
            self.fish_comes(FAILED)
            for _ in range(8):
                if self.marker():
                    self.beat()

        def bare():
            self.fish_comes(FAILED)
            self.strike()

        def stopped():
            self.fish()
            self.call(CmdStop(), "", caller=self.char1)

        return {"quiet": quiet, "a take let go": let_go, "a nibble let be": let_be,
                "a strike on a nibble": bare, "stopped": stopped}

    def test_one_worm_however_it_ends(self):
        faults = []
        for name, end in self.ends().items():
            for worm in self.worms():
                worm.delete()
            self.lay("worms", self.char1)
            self.lay("worms", self.char1)
            end()
            if len(self.worms()) != 1 or self.marker() is not None:
                faults.append((name, len(self.worms())))
        self.assertEqual(faults, [])
        self.assertEqual(self.line.condition, 100)
        self.assertEqual(self.ground.available, 6)

    def test_one_line_in_the_log_however_it_ends(self):
        ends = dict(self.ends())

        def moved():
            self.fish()
            self.char1.move_to(self.room2, quiet=True)
            self.char1.move_to(self.room1, quiet=True)

        def put_down():
            self.fish()
            self.line.move_to(self.room1, quiet=True, move_hooks=False)
            self.beat()
            self.line.move_to(self.char1, quiet=True, move_hooks=False)

        def none_left():
            self.fish_comes(MADE)
            self.ground.available = 0
            self.strike()
            self.ground.available = 6

        ends.update({"moved": moved, "put down": put_down, "none left": none_left})
        faults = []
        for name, end in ends.items():
            self.lay("worms", self.char1)
            before = len(self.activity_records("gather"))
            end()
            lines = self.activity_records("gather")[before:]
            if [(e["command"], e["node"], e["prototype"], e["yields"], e["success"], e["spent"])
                    for e in lines] != [("fish", "feeding ground", None, [], False, ["worm"])]:
                faults.append((name, lines))
        self.assertEqual(faults, [])


class TestStrikeRefused(FishingBase):
    def setUp(self):
        super().setUp()
        # One to spare, so that a second worm taken would be seen.
        self.spare = self.lay("worms", self.char1)

    def nothing_spent(self):
        """Nothing beyond the worm that went on the hook."""
        self.assertEqual(len(self.worms()), 1)
        self.assertEqual(self.ground.available, 6)

    def test_no_line_out(self):
        self.spare.delete()
        self.assertEqual(self.strike(), [NOT_OUT])
        self.nothing_spent()

    def test_another_action_is_no_line_out(self):
        self.fish_comes(MADE)
        timed_actions.interrupt(self.char1)
        timed_actions.start(self.char1, "work", 5, lambda *a: None, label="working")
        self.assertEqual(self.strike(), [NOT_OUT])
        self.assertEqual(timed_actions.is_busy(self.char1).key, "work")
        self.nothing_spent()

    def test_a_quiet_beat_leaves_the_line_out(self):
        self.fish()
        marker = self.marker()
        self.assertEqual(self.strike(), [STILL])
        self.beat()
        self.assertEqual(self.strike(), [STILL])
        self.assertIs(self.marker(), marker)
        self.nothing_spent()

    def test_the_beat_after_a_nibble_is_quiet(self):
        self.fish_comes(FAILED)
        self.beat()
        self.assertEqual(self.strike(), [STILL])
        self.nothing_spent()

    def test_too_late(self):
        self.fish_comes(MADE)
        self.assertEqual(self.beat(), [LET_GO])
        self.assertEqual(self.strike(), [NOT_OUT])
        self.nothing_spent()
        self.assertIsNone(self.marker())

    def test_what_was_put_down_since_the_sign_ends_the_cast(self):
        self.fish_comes(MADE)
        self.line.move_to(self.room1, quiet=True, move_hooks=False)
        self.assertEqual(self.strike(), [NO_LINE])
        self.assertIsNone(self.marker())
        self.nothing_spent()

    def test_a_collapsed_body(self):
        self.fish_comes(MADE)
        self.char1.db.collapsed = True
        self.assertIn("Your hands will not obey you.", self.strike()[0])
        self.nothing_spent()

    def test_a_body_bleeding_too_fast(self):
        self.fish_comes(MADE)
        with mock.patch("world.wounds.out_of_the_fight", return_value=True):
            self.assertEqual(self.strike(), ["You are bleeding too fast for that."])
        self.nothing_spent()


class TestStrikeOnATake(FishingBase):
    def setUp(self):
        super().setUp()
        # The lesson has a class of its own; here it would add a line.
        self.patch("typeclasses.characters.Character.attempt_skill_improvement",
                   return_value=None)

    def hook(self):
        self.fish_comes(MADE)
        return self.strike()

    def test_one_fish_and_one_worm(self):
        self.lay("worms", self.char1)
        self.assertEqual(self.hook(), [HOOKED, RESTS])
        self.assertEqual(self.ground.available, 5)
        self.assertEqual(len(self.worms()), 1)
        self.assertEqual(self.line.condition, 90)

    def test_a_heavy_fish_is_felt(self):
        with mock.patch("world.fishing.measure", return_value=caught(siz=5)):
            self.assertEqual(self.hook()[0], HEAVY)

    def test_the_most_worn_whole_line_is_out(self):
        self.line.condition = 60
        worse, broken = self.lay("hand_line", self.char1), self.lay("hand_line", self.char1)
        worse.condition, broken.condition = 30, 0
        self.hook()
        self.assertEqual((self.line.condition, worse.condition, broken.condition), (60, 20, 0))

    def test_the_catch_is_kept_on_the_cast(self):
        with mock.patch("world.fishing.draw", return_value="cod"):
            self.hook()
        hooked = self.char1.ndb.fishing.hooked
        self.assertEqual(sorted(hooked), ["length_cm", "siz", "species", "weight_kg"])
        self.assertEqual(hooked["species"], "cod")
        self.assertIsNone(fishing.sign_of(self.char1))

    def test_a_slot_of_its_own(self):
        # The last worm is on the hook, and `fish` answers with the slot.
        self.fish_comes(MADE)
        old = self.marker()
        self.first.reset_mock()
        self.strike()
        self.assertIsNot(self.marker(), old)
        self.assertEqual(timed_actions.is_busy(self.char1).label, "playing a fish")
        self.assertEqual(self.first.call_args.args[0], 8)
        self.assertEqual(self.fish(), "You are already playing a fish.")

    def test_the_waits_last_beat_leaves_the_fish_alone(self):
        self.fish_comes(MADE)
        old = self.marker()
        self.strike()
        new = self.marker()
        self.assertEqual(self.beat(old), [])
        self.assertIs(self.marker(), new)

    def test_the_room_reads_one_line(self):
        self.fish_comes(MADE)
        with captured_messages(self.char2) as room:
            self.strike()
        self.assertEqual(len(room), 1)
        self.assertIn(HOOKED_ROOM, room[0])

    def test_a_second_strike(self):
        self.lay("worms", self.char1)
        self.hook()
        self.assertEqual(self.strike(), [ON_ALREADY])
        self.assertEqual(self.ground.available, 5)
        self.assertEqual(len(self.worms()), 1)

    def test_a_move_loses_it(self):
        self.hook()
        with captured_messages(self.char1) as seen:
            self.char1.move_to(self.room2, quiet=True)
        self.assertIn(AWAY, seen)
        self.assertIsNone(self.marker())

    def test_a_reload_leaves_nothing(self):
        self.hook()
        self.assertEqual(
            [a.key for a in self.char1.attributes.all() if "fish" in a.key], [])
        self.char1.nattributes.clear()
        self.assertEqual(self.strike(), [NOT_OUT])


class TestStrikeOnANibble(FishingBase):
    def test_neither_the_stock_nor_a_second_worm(self):
        self.lay("worms", self.char1)
        self.fish_comes(FAILED)
        with captured_messages(self.char2) as room:
            self.assertEqual(self.strike(), [BARE])
        self.assertEqual(len(self.worms()), 1)
        self.assertEqual(self.ground.available, 6)
        self.assertEqual(room, [])

    def test_the_cast_is_over(self):
        self.lay("worms", self.char1)
        self.fish_comes(FAILED)
        old = self.marker()
        self.strike()
        self.assertIsNone(self.marker())
        self.assertEqual(self.beat(old), [])
        self.assertIn(CAST, self.fish())


class TestTheLastFish(FishingBase):
    def test_the_first_strike_has_it(self):
        self.ground.available = 1
        self.lay("hand_line", self.char2)
        self.lay("worms", self.char2)
        self.played(self.char2)
        self.fish_comes(MADE)
        self.fish(self.char2)
        marker = self.marker(self.char2)
        self.chance.return_value = 0.0
        fishing._beat(self.char2, marker)
        fishing._beat(self.char2, marker)
        # Both read a take: the wait takes no fish.
        self.assertEqual(fishing.sign_of(self.char1).kind, "take")
        self.assertEqual(fishing.sign_of(self.char2).kind, "take")
        self.assertEqual(self.ground.available, 1)

        self.assertEqual(self.strike(self.char2)[0], HOOKED)
        self.assertEqual(self.ground.available, 0)
        with mock.patch.object(type(self.char1), "attempt_skill_improvement") as lesson:
            self.assertEqual(self.strike(), [TOO_FEW])
        lesson.assert_not_called()
        self.assertEqual(self.ground.available, 0)
        self.assertEqual(self.worms(), [])
        self.assertIsNone(self.marker())
        self.assertIsNotNone(self.marker(self.char2))


class TestTheLesson(FishingBase):
    def test_the_play_does_not(self):
        # The strike's gate is shut for longer than a fish lasts (FI-T16).
        with mock.patch("world.fishing.measure", return_value=caught()), \
                mock.patch.object(type(self.char1), "attempt_skill_improvement",
                                  return_value=None) as lesson:
            self.fish_comes(MADE)
            self.strike()
            self.does(CmdReel())
            fishing._round(self.char1, self.marker())
            self.does(CmdReel())
        self.assertIsNone(self.marker())
        lesson.assert_called_once()

    def test_a_hooked_fish_teaches(self):
        with mock.patch.object(type(self.char1), "attempt_skill_improvement",
                               return_value=None) as lesson:
            self.fish_comes(MADE)
            lesson.assert_not_called()
            self.strike()
        lesson.assert_called_once_with("fishing", MADE)

    def test_the_angler_reads_the_bar_after_the_fish(self):
        self.fish_comes(MADE)
        seen = self.strike()
        self.assertEqual((seen[0], seen[2]), (HOOKED, RESTS))
        self.assertEqual(len(seen), 3)
        self.assertIn("Fishing", seen[1])
        self.assertGreater(self.char1.skill_xp.get("fishing"), 0)

    def test_nothing_else_does(self):
        with mock.patch.object(type(self.char1), "attempt_skill_improvement") as lesson:
            self.strike()
            self.lay("worms", self.char1)
            self.fish_comes(FAILED)
            self.strike()
            self.fish_comes(MADE)
            self.beat()
        lesson.assert_not_called()


class PlayBase(FishingBase):
    """A cod of SIZ 3 on the line, and no lesson to read beside it."""

    def setUp(self):
        super().setUp()
        self.patch("typeclasses.characters.Character.attempt_skill_improvement",
                   return_value=None)

    def hook(self, runs=False, siz=3, species="cod"):
        """A fish on the hook, and what the angler read at the strike."""
        self.fish_comes(MADE)
        self.next(runs)
        with mock.patch("world.fishing.measure", return_value=caught(siz, species)):
            return self.strike()

    def next(self, runs):
        """What the fish does in the rounds from here on."""
        self.chance.return_value = 0.0 if runs else 0.99

    def round(self):
        """The next beat of the play, as the reactor would call it."""
        with captured_messages(self.char1) as seen:
            fishing._round(self.char1, self.marker())
        return seen

    def reel(self):
        return self.does(CmdReel())

    def slack(self):
        return self.does(CmdSlack())

    def reel_in(self):
        """Reel, round after round, to the end; how many it took (0: no end)."""
        for reeled in range(1, 6):
            self.reel()
            if not self.marker():
                return reeled
            self.round()
        return 0

    def held(self):
        """The fish in the angler's hands."""
        return [o for o in self.char1.contents
                if o.is_typeclass("typeclasses.consumables.Fish", exact=False)]


class TestARound(PlayBase):
    def test_the_test_is_opposed_and_physical(self):
        with mock.patch.object(type(self.char1), "physical_modifier", return_value=-20):
            self.fish_comes(MADE, skill=35)
            with mock.patch("world.fishing.measure", return_value=caught()):
                self.strike()
        # A cod fights at 30.
        self.fought.assert_called_once_with(35, 30, attacker_mod=-20)

    def test_a_test_won_tells_a_run_from_a_rest(self):
        self.assertEqual(self.hook(runs=True), [HOOKED, RUNS])
        self.reel()
        self.next(runs=False)
        self.assertEqual(self.round(), [RESTS])

    def test_one_not_won_tells_neither(self):
        self.fought.return_value = BEATEN
        self.assertEqual(self.hook(runs=True), [HOOKED, MOVES])
        self.reel()
        self.fought.return_value = NEITHER
        self.next(runs=False)
        self.assertEqual(self.round(), [MOVES])

    def test_it_runs_half_the_time(self):
        self.hook()
        self.reel()
        self.chance.return_value = 0.5
        self.assertEqual(self.round(), [RESTS])

    def test_it_runs_just_under_half(self):
        self.fish_comes(MADE)
        self.chance.return_value = 0.49
        self.assertEqual(self.strike()[1], RUNS)

    def test_a_fumble_costs_the_line(self):
        self.hook()
        self.reel()
        self.fought.return_value = FUMBLED
        self.assertEqual(self.round(), [SNAGGED])
        self.assertIsNone(self.line.pk)
        self.assertIsNone(self.marker())
        self.assertEqual(self.held(), [])
        self.assertEqual(self.ground.available, 5)

    def test_a_fumble_at_the_strike(self):
        self.fought.return_value = FUMBLED
        self.assertEqual(self.hook(), [HOOKED, SNAGGED])
        self.assertIsNone(self.line.pk)
        self.assertIsNone(self.marker())

    def test_each_round_sets_the_next(self):
        self.hook()
        self.reel()
        self.later.reset_mock()
        self.round()
        self.later.assert_called_once_with(8, fishing._round, self.char1, self.marker())

    def test_a_round_of_an_old_fish_leaves_the_new_cast_alone(self):
        self.lay("worms", self.char1)
        self.hook()
        old = self.marker()
        timed_actions.interrupt(self.char1)
        self.fish()
        with captured_messages(self.char1) as seen:
            fishing._round(self.char1, old)
        self.assertEqual(seen, [])
        self.assertIsNotNone(self.marker())


class TestTheAnswers(PlayBase):
    def test_reel_on_a_rest_gains(self):
        self.hook()
        self.assertEqual(self.reel(), [GAINED])
        self.assertIsNotNone(self.marker())
        self.assertEqual(self.held(), [])

    def test_reel_on_a_run_within_the_line(self):
        self.hook(runs=True, siz=4)
        self.assertEqual(self.reel(), [HELD])
        self.assertIsNotNone(self.line.pk)
        self.assertIsNotNone(self.marker())

    def test_reel_on_a_run_over_the_lines_siz_parts_it(self):
        self.hook(runs=True, siz=5)
        self.assertEqual(self.reel(), [PARTED])
        self.assertIsNone(self.line.pk)
        self.assertIsNone(self.marker())
        self.assertEqual(self.ground.available, 5)

    def test_reel_on_a_rest_is_safe_with_a_heavy_fish(self):
        self.hook(siz=8)
        self.assertEqual(self.reel(), [GAINED])
        self.assertIsNotNone(self.line.pk)

    def test_slack_on_a_run_saves_the_line(self):
        self.hook(runs=True, siz=8)
        self.assertEqual(self.slack(), [LET_RUN])
        self.assertIsNotNone(self.line.pk)
        self.assertIsNotNone(self.marker())

    def test_slack_on_a_rest_loses_the_fish(self):
        self.hook()
        self.assertEqual(self.slack(), [LOOSE])
        self.assertIsNone(self.marker())
        self.assertIsNotNone(self.line.pk)
        self.assertEqual(self.ground.available, 5)

    def test_silence_is_slack(self):
        self.hook(runs=True)
        self.next(runs=False)
        self.assertEqual(self.round(), [LET_RUN, RESTS])
        self.assertEqual(self.round(), [LOOSE])
        self.assertIsNone(self.marker())

    def test_one_answer_a_round(self):
        self.hook()
        self.reel()
        self.assertEqual(self.reel(), [ANSWERED])
        self.assertEqual(self.slack(), [ANSWERED])
        self.assertIsNotNone(self.marker())
        self.assertEqual(self.held(), [])

    def test_a_reel_in_the_last_round_lands_it(self):
        self.hook()
        self.reel()
        self.round()
        self.assertEqual(self.reel(), [LANDED])
        self.assertIsNone(self.marker())

    def test_after_the_last_round_it_only_rests(self):
        self.hook(runs=True)
        self.slack()
        self.round()
        self.slack()
        tested = self.fought.call_count
        self.assertEqual(self.round(), [SPENT])
        self.assertEqual(self.fought.call_count, tested)
        self.assertEqual(self.reel(), [LANDED])

    def test_a_spent_fish_given_slack_is_gone(self):
        self.hook(runs=True)
        self.slack()
        self.round()
        self.slack()
        self.round()
        self.assertEqual(self.round(), [LOOSE])
        self.assertIsNone(self.marker())

    def test_the_rounds_are_the_species(self):
        faults = []
        for species, rounds in (("mackerel", 1), ("cod", 2), ("conger", 3)):
            self.lay("worms", self.char1)
            self.hook(species=species)
            if self.reel_in() != rounds:
                faults.append(species)
            self.next(runs=False)
        self.assertEqual(faults, [])


class TestPlayRefused(PlayBase):
    def test_no_line_out(self):
        self.assertEqual((self.reel(), self.slack()), ([NOT_OUT], [NOT_OUT]))

    def test_no_fish_on_it(self):
        self.fish()
        marker = self.marker()
        self.assertEqual((self.reel(), self.slack()), ([NO_FISH], [NO_FISH]))
        self.assertIs(self.marker(), marker)

    def test_a_collapsed_body(self):
        self.hook()
        self.char1.db.collapsed = True
        self.reel()
        self.slack()
        self.assertEqual(self.held(), [])

    def test_a_body_bleeding_too_fast(self):
        self.hook()
        with mock.patch("world.wounds.out_of_the_fight", return_value=True):
            seen = (self.reel(), self.slack())
        self.assertEqual(seen, (["You are bleeding too fast for that."],) * 2)


class TestTheLanding(PlayBase):
    def land(self, siz=3, ran=False):
        """Reel a cod in, its first round a run or a rest; the last lines."""
        self.hook(runs=ran, siz=siz)
        self.reel()
        self.next(runs=False)
        self.round()
        return self.reel()

    def test_the_fish_is_in_the_hands(self):
        self.assertEqual(self.land(), [LANDED])
        (fish,) = self.held()
        self.assertEqual(
            (fish.species, fish.length_cm, fish.weight_kg, fish.siz, fish.damage),
            ("cod", 46, 0.97, 3, "whole"))
        self.assertEqual(self.ground.available, 5)
        self.assertEqual(self.line.condition, 90)

    def test_reeling_against_a_run_bruises_it(self):
        self.land(ran=True)
        self.assertEqual(self.held()[0].damage, "bruised")

    def test_at_the_lines_own_siz_it_is_torn(self):
        self.land(siz=4, ran=True)
        self.assertEqual(self.held()[0].damage, "torn")

    def test_at_the_lines_own_siz_and_reeled_at_rest_it_is_whole(self):
        self.land(siz=4)
        self.assertEqual(self.held()[0].damage, "whole")

    def test_a_run_in_the_last_round(self):
        self.hook()
        self.reel()
        self.next(runs=True)
        self.round()
        self.assertEqual(self.reel(), [HELD, LANDED])
        self.assertEqual(self.held()[0].damage, "bruised")

    def test_the_room_hears_of_a_large_one(self):
        with captured_messages(self.char2) as room:
            self.assertEqual(self.land(siz=5), [LANDED_LARGE])
        self.assertEqual(len([line for line in room if LANDED_ROOM in line]), 1)

    def test_and_of_no_smaller(self):
        with captured_messages(self.char2) as room:
            self.land(siz=4)
        self.assertEqual([line for line in room if "lifts" in line], [])

    def test_a_full_pack(self):
        with mock.patch.object(type(self.char1), "receive_or_set_down",
                               side_effect=lambda objs: objs):
            seen = self.land()
        self.assertEqual(seen, [LANDED, "You cannot carry the cod; you set it down."])

    def test_a_line_worn_through_lands_it_and_is_told_of(self):
        self.line.condition = 10
        self.assertEqual(self.land(), [LANDED, WORN])
        self.assertTrue(self.line.is_broken)

    def test_a_fault_gives_the_fish_back(self):
        self.hook()
        self.reel()
        self.round()
        with mock.patch("world.fishing.FILL", {}), \
                mock.patch("world.fishing.logger.log_trace") as trace:
            self.assertEqual(self.reel(), [FAULT])
        trace.assert_called_once()
        self.assertEqual(self.held(), [])
        self.assertEqual(self.ground.available, 6)
        self.assertIsNone(self.marker())

    def test_a_fault_never_fills_the_ground_past_its_most(self):
        self.hook()
        self.reel()
        self.round()
        self.ground.available = 6
        with mock.patch("world.fishing.FILL", {}), \
                mock.patch("world.fishing.logger.log_trace"):
            self.reel()
        self.assertEqual(self.ground.available, 6)

    def test_every_species_is_landed(self):
        # tests/test_material_registry.py counts this road as the raw fish's
        # source, for each species of the table.
        faults = []
        for species in fishing.SPECIES:
            self.lay("worms", self.char1)
            self.ground.available = 6
            self.line.condition = 100
            self.next(runs=False)
            self.hook(species=species)
            self.reel_in()
            if [fish.species for fish in self.held()] != [species]:
                faults.append(species)
            for fish in self.held():
                fish.delete()
        self.assertEqual(faults, [])


class TestTheFishIsLost(PlayBase):
    def is_lost(self):
        self.assertIsNone(self.marker())
        self.assertEqual(self.ground.available, 5)
        self.assertEqual(self.held(), [])
        self.assertEqual(self.line.condition, 90)
        self.assertEqual(len(self.activity_records("gather")), 1)

    def test_a_move(self):
        self.hook()
        with captured_messages(self.char1) as seen:
            self.char1.move_to(self.room2, quiet=True)
        self.assertIn(AWAY, seen)
        self.is_lost()

    def test_stop(self):
        self.hook()
        self.assertEqual(self.call(CmdStop(), "", caller=self.char1), AWAY)
        self.is_lost()

    def test_stop_tells_of_a_line_worn_through(self):
        self.line.condition = 10
        self.hook()
        self.assertEqual(self.does(CmdStop()), [AWAY, WORN])

    def test_the_line_put_down(self):
        self.hook()
        self.line.move_to(self.room1, quiet=True, move_hooks=False)
        self.assertEqual(self.reel(), [AWAY])
        self.is_lost()

    def test_the_line_put_down_and_another_in_the_pack(self):
        self.lay("hand_line", self.char1)
        self.hook()
        self.line.move_to(self.room1, quiet=True, move_hooks=False)
        self.assertEqual(self.round(), [AWAY])
        self.is_lost()

    def test_a_move_without_hooks(self):
        self.hook()
        self.char1.move_to(self.room2, quiet=True, move_hooks=False)
        self.assertEqual(self.round(), [AWAY])
        self.is_lost()

    def test_a_log_out(self):
        # The worm, the wear and the fish are paid; nothing is said or logged.
        self.hook()
        with mock.patch.object(type(self.char1), "may_hold_slot", return_value=False):
            self.assertEqual(self.round(), [])
        self.assertIsNone(self.marker())
        self.assertEqual(self.ground.available, 5)
        self.assertEqual(self.line.condition, 90)
        self.assertEqual(self.activity_records("gather"), [])


class TestThePlayIsLogged(PlayBase):
    def the_line(self):
        (entry,) = self.activity_records("gather")
        return entry

    def test_a_landed_fish(self):
        self.hook(runs=True)
        self.reel()
        self.round()
        self.reel()
        entry = self.the_line()
        self.assertEqual(
            (entry["command"], entry["node"], entry["prototype"], entry["yields"],
             entry["success"]),
            ("fish", "feeding ground", "cod", ["cod"], True))
        self.assertEqual(
            (entry["species"], entry["length_cm"], entry["weight_kg"], entry["damage"]),
            ("cod", 46, 0.97, "bruised"))
        self.assertNotIn("spent", entry)

    def test_a_fish_that_gets_off(self):
        self.hook()
        self.slack()
        entry = self.the_line()
        self.assertEqual(
            (entry["prototype"], entry["yields"], entry["success"], entry["spent"]),
            ("cod", [], False, ["worm"]))
        self.assertNotIn("damage", entry)

    def test_a_line_that_parts(self):
        self.hook(runs=True, siz=5)
        self.reel()
        self.assertEqual(self.the_line()["spent"], ["worm", "hand line"])

    def test_a_fumble(self):
        self.fought.return_value = FUMBLED
        self.hook()
        self.assertEqual(self.the_line()["spent"], ["worm", "hand line"])

    def test_a_fault(self):
        self.hook(species="mackerel")
        with mock.patch("world.fishing.FILL", {}), \
                mock.patch("world.fishing.logger.log_trace"):
            self.reel()
        self.assertEqual((self.the_line()["success"], self.the_line()["spent"]),
                         (False, ["worm"]))


class TestTheCommands(FishingBase):
    def test_they_are_in_the_characters_set(self):
        names = [cmd.key for cmd in CharacterCmdSet().commands]
        self.assertEqual(
            [names.count(name) for name in ("fish", "strike", "reel", "slack")], [1, 1, 1, 1])

    def test_they_take_no_other_commands_name(self):
        mine = {"fish", "strike", "reel", "slack"}
        others = {
            name for cmd in CharacterCmdSet().commands if cmd.key not in mine
            for name in [cmd.key, *cmd.aliases]
        }
        self.assertEqual(mine & others, set())
        self.assertEqual(
            [cmd.aliases for cmd in (CmdFish, CmdStrike, CmdReel, CmdSlack)], [[], [], [], []])

    def test_the_help_names_the_answers(self):
        faults = [cmd.key for cmd in (CmdFish, CmdStrike, CmdReel, CmdSlack)
                  if "|wreel|n" not in cmd.__doc__ or "|wslack|n" not in cmd.__doc__]
        self.assertEqual(faults, [])

    def test_the_help_names_the_place_and_what_to_bring(self):
        text = CmdFish.__doc__
        missing = [word for word in ("feeding ground", "shore", "hand line", "worm", "strike",
                                     "Each cast costs a worm")
                   if word not in text]
        self.assertEqual(missing, [])

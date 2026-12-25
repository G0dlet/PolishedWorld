"""
`fish`, and the wait at a feeding ground (Fishing Decomposition, Task FI-T14;
FID9, Fishing Design FP4 and G2).

The wait is a chain of beats in the timed-action slot, eight real seconds
apart, at most eight of them. From the second one a fish may come: a species
is drawn and tested once, and the sign says how it went, a take or a nibble.
A sign stands for its own beat, which is the window `strike` will read
(FI-T15). Nothing is spent here.

WHAT EACH CLASS PUTS PRESSURE ON
--------------------------------
* TestRefused -- a reason for each thing that is missing, in one order: the
  body, the ground (FIM33), the line (FIM34), a broken line (FIM69), the bait
  (FIM35), the slot. A refusal leaves the slot empty and the room unaware.
* TestTheCast -- the slot is taken under its key and label (FIM36), the first
  beat is set eight seconds off, and the room hears the cast.
* TestTheBeats -- one line a beat to the angler alone, eight beats and an
  end, and no fish on the first.
* TestTheSign -- a made test is a take and a failed one a nibble (FIM72), the
  test's skill and modifier, an empty ground has none (FIM73), and the sign
  lies for its own beat (FIM74) where `sign_of` reads it.
* TestTheWords -- the same sign in two wordings by the skill (FIM70).
* TestCutShort -- a move, `stop`, a reload and a log-out; what is dropped
  during the wait ends it (FIM71); a beat of a cast that is over does nothing
  (FIM37), and neither is its sign read (FIM75).
* TestNothingIsSpent -- the worm, the line, the stock and the log.
* TestTheCommand -- in the character's set, and `eat fish` is still `eat`'s.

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
from commands.fishing_commands import CmdFish
from commands.work_commands import CmdWork
from world import fishing, timed_actions

from tests.names_fixture import describe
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
LET_GO = "The line goes slack. Whatever it was has let go, and you draw it in."
NOTHING = "Nothing takes. You draw in the line, the worm untouched."
EMPTY = "Nothing takes. You draw in the line, the worm untouched. Nothing is stirring here for now."
STOPPED = "You draw in your line."

MADE = {"success": True, "result": "success", "roll": 10}
FAILED = {"success": False, "result": "failure", "roll": 90}


class FishingBase(EvenniaCommandTest):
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
        # 0.99 is no fish and 0.0 is one, on any beat that may have one.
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
        self.fish()
        marker = self.marker()
        self.assertEqual(self.fish(), "You are already fishing.")
        self.assertIs(self.marker(), marker)

    def test_another_action_under_way(self):
        timed_actions.start(self.char1, "work", 5, lambda *a: None, label="working")
        self.assertEqual(self.fish(), "You are already working.")
        self.assertEqual(timed_actions.is_busy(self.char1).key, "work")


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
        faults = []
        for thing, line in ((self.line, NO_LINE), (self.worm, NO_BAIT)):
            self.fish()
            thing.move_to(self.room1, quiet=True, move_hooks=False)
            seen = self.beat()
            if seen != [line] or self.marker() is not None:
                faults.append((thing.key, seen))
            timed_actions.interrupt(self.char1)
            thing.move_to(self.char1, quiet=True, move_hooks=False)
        self.assertEqual(faults, [])

    def test_a_move_without_hooks_ends_the_wait(self):
        self.fish()
        self.char1.move_to(self.room2, quiet=True, move_hooks=False)
        self.assertEqual(self.beat(), [NO_GROUND])
        self.assertIsNone(self.marker())


class TestNothingIsSpent(FishingBase):
    def test_a_take_let_go(self):
        with mock.patch("world.activity_log.record") as log:
            self.fish_comes(MADE)
            self.beat()
        self.assertEqual(self.worm.location, self.char1)
        self.assertEqual(self.line.condition, 100)
        self.assertEqual(self.ground.available, 6)
        log.assert_not_called()

    def test_two_anglers_may_read_a_sign_of_the_last_fish(self):
        self.ground.available = 1
        self.lay("hand_line", self.char2)
        self.lay("worms", self.char2)
        # char2 has no session here, and an unplayed body holds no slot.
        patcher = mock.patch.object(type(self.char2), "may_hold_slot", return_value=True)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.fish_comes(MADE)
        self.fish(self.char2)
        marker = self.marker(self.char2)
        self.chance.return_value = 0.0
        fishing._beat(self.char2, marker)
        fishing._beat(self.char2, marker)
        self.assertEqual(fishing.sign_of(self.char1).kind, "take")
        self.assertEqual(fishing.sign_of(self.char2).kind, "take")
        self.assertEqual(self.ground.available, 1)


class TestTheCommand(FishingBase):
    def test_it_is_in_the_characters_set(self):
        names = [cmd.key for cmd in CharacterCmdSet().commands]
        self.assertEqual(names.count("fish"), 1)

    def test_it_takes_no_other_commands_name(self):
        cmdset = CharacterCmdSet()
        mine = {"fish"}
        others = {
            name for cmd in cmdset.commands if cmd.key != "fish"
            for name in [cmd.key, *cmd.aliases]
        }
        self.assertEqual(mine & others, set())
        self.assertEqual(CmdFish.aliases, [])

    def test_the_help_names_the_place_and_what_to_bring(self):
        text = CmdFish.__doc__
        missing = [word for word in ("feeding ground", "shore", "hand line", "worm")
                   if word not in text]
        self.assertEqual(missing, [])

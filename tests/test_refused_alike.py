"""
Tests for one refusal for three states (Sleep and Bedroll NI-T6, NID4): the
sleeping, the fallen and the senseless are refused the same commands, and a new
command is refused or free by somebody's choice.

Each class presses one bug:

    TestTheLists       a command in neither list, or in two
    TestRefused        a command that asks nothing, asks after it has read its
                       words, or answers one state with another's line
    TestFree           a word or a sheet that a sleeper is refused
    TestOwnAnswer      `stop` and `sleep` that read as the sleeper's refusal
    TestTwoAtOnce      the lighter reason given for the graver
    TestDeeds          something taken, paid, worn, mended or learned in sleep
    TestTheTable       goods offered or a deal closed in sleep
    TestTheWalk        a step that wakes, is told of twice, or is paid for with
                       a free blow
    TestTheSlot        a sleep refused its own slot, or not given it back

The clock and the fixtures are `tests/test_sleeping.py`'s and
`tests/test_collapse.py`'s. The lines are written by hand.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_refused_alike
"""

from unittest import mock

from evennia import create_object
from evennia.contrib.game_systems.barter import barter as barter_module
from evennia.prototypes.spawner import spawn

from commands.consumption_commands import CmdSleep, CmdWake
from commands.default_cmdsets import CharacterCmdSet
from commands.fight_commands import CmdStop
from tests.test_collapse import CollapseTestBase, _lines
from tests.test_fight_leave import _accounts
from tests.test_work_command import captured_messages
from world import fight, sleep, timed_actions, wounds
from world.barter import PWTradeHandler

ASLEEP = "You are asleep. wake gets you up."
ASLEEP_RAW = "You are asleep. |wwake|n gets you up."
SENSELESS = "You lie senseless where you fell."
HANDS = "Your hands will not obey you."
LEGS = "Your legs will not carry you."
FELL = "You are already lying where you fell."

# What takes hands or feet, and what a collapsed body is told.
REFUSED = {
    **dict.fromkeys((
        "aim", "attack", "build fire", "build lean-to", "cover", "craft",
        "disassemble", "drink", "drop", "eat", "empty", "feed fire", "fish",
        "forage", "get", "give", "harvest", "inscribe", "learn", "load",
        "operate", "pay", "pitch tent", "pour", "put", "reel", "refill",
        "remove", "repair", "scribe", "shoot", "slack", "strike",
        "take down tent", "teach", "trade", "treat", "uncover", "unwield",
        "wear", "wield", "work"), HANDS),
    **dict.fromkeys(("north", "south", "east", "west", "hunt"), LEGS),
    "rest": FELL,
}
# Looking, speech, and what one knows of oneself.
FREE = {
    "look", "say", "whisper", "emote", "pose", "introduce", "invite", "recog",
    "forget", "setdesc", "nick", "sheet", "stats", "status", "skills",
    "progress", "recipes", "inventory", "wallet", "hero", "tactics", "time",
    "help", "access", "@about", "@time",
}
# The sleep's own: each has an answer for every state.
OWN_ANSWER = {"sleep", "wake", "stop"}

# The set that comes with a trade (`barter.CmdsetTrade`).
TRADE_REFUSED = {"offer", "accept"}
TRADE_FREE = {"trade help", "decline", "evaluate", "status", "end trade"}


class RefusalTestBase(CollapseTestBase):

    def setUp(self):
        super().setUp()
        # A player's rights and no more: the staff's commands are not listed.
        self.account.is_superuser = False
        self.account.save()
        self.account.permissions.clear()
        self.account.permissions.add("Player")
        self.char1.permissions.clear()

    def commands(self):
        """Every command a player's character has, by its key."""
        return {command.key: command for command in CharacterCmdSet(self.char1)
                if command.access(self.char1, "cmd")}

    def asleep(self):
        self.lie_down(20, 20)

    def down(self):
        self.fall()

    def senseless(self):
        self.body(20, 20)
        with mock.patch("world.wounds.delay"):
            wounds.knock_out(self.char1, "head", 10)

    def typed(self, command, words=""):
        """All that char1 reads when it types `command`."""
        return self.call(command, words, caller=self.char1, cmdset=CharacterCmdSet(self.char1))


class TestTheLists(RefusalTestBase):

    def test_every_command_stands_in_one_list(self):
        listed = [*REFUSED, *FREE, *OWN_ANSWER]
        self.assertEqual(len(listed), len(set(listed)), "a command stands in two lists")
        self.assertEqual(
            sorted(self.commands()), sorted(listed),
            "a new command: does it take hands or feet (REFUSED, and "
            "`refuse_if_collapsed` first in its func), or not (FREE)?")

    def test_every_command_of_a_trade_too(self):
        listed = [*TRADE_REFUSED, *TRADE_FREE]
        self.assertEqual(sorted(command.key for command in barter_module.CmdsetTrade()),
                         sorted(listed))


class TestRefused(RefusalTestBase):
    """Typed with no word after it: a usage line would show a late question."""

    def refused(self, lines):
        commands = self.commands()
        for key, line in lines.items():
            with self.subTest(command=key):
                self.assertEqual(self.typed(type(commands[key])(), "x"), line)

    def test_asleep(self):
        self.asleep()
        record, slot = dict(self.char1.db.sleep), self.slot()
        self.refused(dict.fromkeys(REFUSED, ASLEEP))
        self.assertEqual(dict(self.char1.db.sleep), record)
        self.assertIs(self.slot(), slot)

    def test_collapsed(self):
        self.down()
        slot = self.slot()
        self.refused(REFUSED)
        self.assert_down()
        self.assertIs(self.slot(), slot)

    def test_senseless(self):
        self.senseless()
        self.refused(dict.fromkeys(REFUSED, SENSELESS))
        self.assertIsNone(self.slot())

    def test_awake_none_of_them_says_it(self):
        commands = self.commands()
        for key in REFUSED:
            with self.subTest(command=key):
                said = self.typed(type(commands[key])(), "x")
                for line in (ASLEEP, SENSELESS, HANDS, LEGS, FELL):
                    self.assertNotIn(line, said)
                timed_actions.interrupt(self.char1)


class TestFree(RefusalTestBase):

    def answers(self):
        commands = self.commands()
        for key in sorted(FREE):
            with self.subTest(command=key):
                said = self.typed(type(commands[key])(), "")
                self.assertTrue(said)
                for line in (ASLEEP, SENSELESS, HANDS, LEGS, FELL):
                    self.assertNotIn(line, said)

    def test_asleep(self):
        self.asleep()
        self.answers()
        self.assertTrue(sleep.is_asleep(self.char1))

    def test_collapsed(self):
        self.down()
        self.answers()
        self.assert_down()

    def test_senseless(self):
        self.senseless()
        self.answers()

    def test_a_sleeper_is_heard(self):
        self.asleep()
        with captured_messages(self.char2) as room:
            self.typed(self.commands()["say"], "five more minutes")
        self.assertIn("five more minutes", "\n".join(_lines(room)))


class TestOwnAnswer(RefusalTestBase):

    def test_stop_wakes_a_sleeper(self):
        self.asleep()
        self.assertIn("You wake, and get to your feet.", self.typed(CmdStop()))
        self.assertFalse(sleep.is_asleep(self.char1))

    def test_sleep_typed_twice(self):
        self.asleep()
        self.assertEqual(self.typed(CmdSleep()), "You are already asleep.")
        self.assertTrue(sleep.is_asleep(self.char1))

    def test_wake(self):
        self.asleep()
        self.assertIn("You wake, and get to your feet.", self.typed(CmdWake()))

    def test_the_senseless(self):
        self.senseless()
        for command in (CmdStop, CmdSleep, CmdWake):
            self.assertEqual(self.typed(command()), SENSELESS)


class TestTwoAtOnce(RefusalTestBase):
    """Asked of the body itself, for a command that would say HANDS."""

    def told(self):
        with captured_messages(self.char1) as seen:
            self.assertTrue(self.char1.refuse_if_collapsed(HANDS))
        return _lines(seen)

    def test_fallen_and_asleep(self):
        self.down()
        self.assertTrue(sleep.is_asleep(self.char1))            # premise
        self.assertEqual(self.told(), [HANDS])

    def test_fallen_and_up_from_nothing(self):
        self.down()
        self.world.run(15)
        self.assertFalse(self.char1.db.collapsed)               # premise
        self.assertEqual(self.told(), [ASLEEP_RAW])

    def test_fallen_and_senseless(self):
        self.senseless()
        self.char1.db.collapsed = True
        self.assertEqual(self.told(), [SENSELESS])

    def test_asleep_and_senseless(self):
        self.asleep()
        record = dict(self.char1.db.sleep)
        self.senseless()
        # The wound ends the sleep; a record is put back by hand.
        self.char1.db.sleep = record
        self.assertEqual(self.told(), [SENSELESS])

    def test_asleep_and_laid_on_the_ground(self):
        self.asleep()
        with mock.patch.object(fight, "lies", return_value=True):
            self.exit.at_traverse(self.char1, self.room2)
            self.assertEqual(self.typed(self.commands()["north"]), ASLEEP)

    def test_awake(self):
        with captured_messages(self.char1) as seen:
            self.assertFalse(self.char1.refuse_if_collapsed(HANDS))
        self.assertEqual(_lines(seen), [])


class TestDeeds(RefusalTestBase):
    """The same words in sleep and awake: nothing, and then the deed."""

    def deed(self, key, words, done):
        """`done` reads whether it has happened."""
        self.asleep()
        self.assertFalse(done())                                # premise
        command = type(self.commands()[key])
        self.assertEqual(self.typed(command(), words), ASLEEP)
        self.assertFalse(done())
        self.typed(CmdWake())
        said = self.typed(command(), words)
        self.assertTrue(done(), said)

    def thing(self, where, key="pebble"):
        return create_object("typeclasses.objects.Object", key=key, location=where)

    def test_get(self):
        pebble = self.thing(self.room1)
        self.deed("get", "pebble", lambda: pebble.location == self.char1)

    def test_drop(self):
        pebble = self.thing(self.char1)
        self.deed("drop", "pebble", lambda: pebble.location == self.room1)

    def test_give(self):
        self.char1.recog.add(self.char2, "Maren")
        pebble = self.thing(self.char1)
        self.deed("give", "pebble = Maren", lambda: pebble.location == self.char2)

    def test_pay(self):
        self.char1.recog.add(self.char2, "Maren")
        self.char1.currency.add(50, source="admin_correction")
        with _accounts(self.char1):                 # a statue takes no coin
            self.deed("pay", "5 copper to Maren", lambda: self.char2.currency.value == 5)

    def test_wear_and_remove(self):
        shirt = create_object("typeclasses.clothing.ClothingWithBuffs", key="shirt", location=self.char1)
        self.deed("wear", "shirt", lambda: bool(shirt.db.worn))
        self.deed("remove", "shirt", lambda: not shirt.db.worn)

    def test_learn(self):
        (scroll,) = spawn("scroll")     # a real one: nothing else teaches (MHD8)
        scroll.stamp("cloth")
        scroll.location = self.char1
        self.assertFalse(self.char1.knows_recipe("cloth"))      # premise
        self.deed("learn", "scroll", lambda: self.char1.knows_recipe("cloth"))
        self.assertIsNone(scroll.pk)

    def test_craft(self):
        for _ in range(3):
            spawn("PLANT_FIBER")[0].location = self.char1
        self.deed("craft", "twine from 1-fiber, 2-fiber, 3-fiber",
                  lambda: getattr(self.slot(), "key", None) == "craft")


class TestTheTable(RefusalTestBase):

    def setUp(self):
        super().setUp()
        self.char1.currency.add(50, source="admin_correction")
        self.handler = PWTradeHandler(self.char1, self.char2)
        self.handler.join(self.char2)
        self.table = {command.key: type(command)
                      for command in barter_module.CmdsetTrade()}

    def test_offer(self):
        self.asleep()
        self.assertEqual(self.typed(self.table["offer"](), "5 copper"), ASLEEP)
        self.assertFalse(self.handler.part_a_currency)

    def test_accept_closes_no_deal(self):
        self.handler.offer(self.char1, currency=5)
        self.handler.accept(self.char2)
        self.asleep()
        self.assertEqual(self.typed(self.table["accept"]()), ASLEEP)
        self.assertEqual(self.char1.currency.value, 50)
        self.assertTrue(self.handler.trade_started)
        self.typed(CmdWake())
        self.typed(self.table["accept"]())
        self.assertEqual(self.char1.currency.value, 45)

    def test_the_fallen(self):
        self.down()
        for key in TRADE_REFUSED:
            self.assertEqual(self.typed(self.table[key](), "5 copper"), HANDS)

    def test_the_senseless(self):
        self.senseless()
        for key in TRADE_REFUSED:
            self.assertEqual(self.typed(self.table[key](), "5 copper"), SENSELESS)

    def test_a_sleeper_may_end_it(self):
        self.asleep()
        self.assertNotIn(ASLEEP, self.typed(self.table["end trade"]()))
        self.assertIsNone(self.char1.ndb.tradehandler)
        self.assertTrue(sleep.is_asleep(self.char1))


class TestTheWalk(RefusalTestBase):

    def walk(self):
        with captured_messages(self.char1) as seen:
            self.exit.at_traverse(self.char1, self.room2)
        return _lines(seen)

    def test_it_is_refused_once_and_the_sleep_runs_on(self):
        self.asleep()
        slot = self.slot()
        self.assertEqual(self.walk(), [ASLEEP_RAW])
        self.assertEqual(self.char1.location, self.room1)
        self.assertTrue(sleep.is_asleep(self.char1))
        self.assertIs(self.slot(), slot)

    def test_no_free_blow_is_given(self):
        self.asleep()
        with mock.patch.object(fight, "disengage", return_value=False) as asked:
            self.assertEqual(self.walk(), [ASLEEP_RAW])
        asked.assert_not_called()

    def test_awake_it_walks(self):
        self.asleep()
        self.typed(CmdWake())
        self.walk()
        self.assertEqual(self.char1.location, self.room2)

    def test_a_teleport_takes_a_sleeper_and_wakes_it(self):
        self.asleep()
        self.assertTrue(self.char1.move_to(self.room2, quiet=True, move_type="teleport"))
        self.assertFalse(sleep.is_asleep(self.char1))


class TestTheSlot(RefusalTestBase):

    def test_a_refusal_gives_a_sleeper_its_slot_back(self):
        self.asleep()
        self.char1.ndb.timed_action = None
        self.assertEqual(self.typed(self.commands()["craft"]), ASLEEP)
        self.assertEqual((self.slot().key, self.slot().label), ("sleep", "asleep"))

    def test_the_sleep_is_not_refused_its_own_slot(self):
        """`sleep.arm` and the end of a collapse ask `start_refusal`."""
        self.asleep()
        self.assertIsNone(self.char1.start_refusal())

"""
The commands' room messages name the actor as each reader knows them.
Names, Task NM-T9 (docs/PolishedWorld_Combat_Decomposition.md, NM12; the
Names note's K4, UP10, UP11).

Every site in `commands/` that told the room who acted (§4: one by `.key`,
twelve by `get_display_name()` with no looker) sends `$You()` through
`msg_contents` with the actor as `from_obj`, so the room's line is resolved
per reader and starts with the capital `$You()` gives (NM-T9 lock 1B).

WHAT EACH TEST PUTS PRESSURE ON
-------------------------------
Each site is driven by its real command. Two readers stand in the room:
char3, a stranger, and char4, who has `recog`ed the actor as *mia of the
Ford* and the payee as *bob*. Each must read their own name for the actor --
the short description with its capital, or the label with its capital and
the rest as written -- and neither line may hold a key (`Char`, `Char2`).
A site restored to `get_display_name()` with no looker fails the
recogniser's assertion (NMM14); one restored to `.key` fails both.

The lower-case recog is deliberate: it is the one reader for whom `$You()`'s
capital and a plain format differ, so it tells the two apart.

A BODY IN A SENTENCE (Close Combat ML-T4, MLD11)
-------------------------------------------------
`TestABodyInASentence` reads `name_in_sentence` and `names.InSentence` as
both readers read them. char1 is awake (its session) and char2, with none in
a bare test, is a statue: the body PV1's line names. A creature and a statue
take *the*, outside the statue's colour so that `$You()`'s capital lands on
it; a living character takes nothing, its short description carrying its own
article and a recog being a name. A living character given an article fails
the living test (MLM8); a statue without one fails the statue's two (MLM9).
`TestCreatureFelled` reads the room's line at a kill, *... fells the
testhare.*; the line restored to the key fails it (MLM11).

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_names_room_messages
"""

from unittest import mock

from django.test import override_settings
from evennia import create_object
from evennia.prototypes.spawner import spawn
from evennia.utils import ansi
from evennia.utils.test_resources import EvenniaCommandTest

from commands.consumption_commands import CmdDrink, CmdEat, CmdEmpty, CmdPour, CmdRest
from commands.currency_commands import CmdPay
from commands.foraging_commands import CmdForage, CmdRefill
from commands.hunting_commands import CmdHarvest
from commands.work_commands import TEMPLE_TASKS, CmdWork, _finish_task
from tests.names_fixture import describe, shown
from tests.test_craft_command import CraftFixtureMixin
from tests.test_currency import LedgerIsolationMixin
from tests.test_currency_commands import SecondSessionMixin
from tests.test_work_command import WorkTestBase, _marker_of
from typeclasses.characters import _collapse_tick, _rest_tick
from world import fatigue as fatigue_rules
from world import creature_wounds, names

CHARACTER = "typeclasses.characters.Character"
LABEL = "mia of the Ford"      # char4's recog of the actor, char1
SEEN_BY_LABEL = "Mia of the Ford"
PAYEE_LABEL = "bob"            # char4's recog of char2


class _Readers:
    """
    char3 (a stranger) and char4 (a recogniser) in room1, their `msg` caught.

    Mixed in before the test base, so `setUp` runs after the base's own and
    char1 and char2 exist.
    """

    character_typeclass = CHARACTER

    def setUp(self):
        super().setUp()
        self.char3 = create_object(CHARACTER, key="Char3", location=self.room1, home=self.room1)
        self.char4 = create_object(CHARACTER, key="Char4", location=self.room1, home=self.room1)
        describe(self.char1, self.char2, self.char3, self.char4)
        self.char4.recog.add(self.char1, LABEL)
        self.char4.recog.add(self.char2, PAYEE_LABEL)
        for reader in (self.char3, self.char4):
            reader.msg = mock.Mock()

    def lines(self, reader):
        out = []
        for call in reader.msg.call_args_list:
            text = call.kwargs.get("text", call.args[0] if call.args else None)
            text = text[0] if isinstance(text, tuple) else text
            if text:
                out.append(ansi.strip_ansi(str(text)))
        return out

    def assert_read(self, rest, stranger=None, recogniser=None):
        """
        Each reader has exactly one line ending in `rest`, which names the
        actor as they know them: `<Short description> <rest>` for the
        stranger, `<Label> <rest>` for the recogniser (or the full lines given).
        """
        stranger = stranger or f"{shown(self.char1)[:1].upper()}{shown(self.char1)[1:]} {rest}"
        recogniser = recogniser or f"{SEEN_BY_LABEL} {rest}"
        for reader, expected in ((self.char3, stranger), (self.char4, recogniser)):
            with self.subTest(reader=reader.key):
                read = [line for line in self.lines(reader) if line.endswith(rest)]
                self.assertEqual(read, [expected])
                self.assertNotIn("Char", read[0])


class TestConsumption(_Readers, EvenniaCommandTest):
    def test_eat(self):  # consumption_commands.py:62, by .key
        create_object("typeclasses.consumables.Food", key="testbread", location=self.char1)
        self.char1.traits.hunger.current = 50
        self.call(CmdEat(), "testbread", caller=self.char1)
        self.assert_read("eats testbread.")

    def test_drink_at_a_source(self):  # :193
        spawn("spring")[0].location = self.room1
        self.char1.traits.thirst.current = 10
        self.call(CmdDrink(), "", caller=self.char1)
        self.assert_read("kneels at the natural spring and drinks.")

    def test_empty(self):  # :240
        skin = spawn("waterskin")[0]
        skin.location = self.char1
        skin.charges = 4
        skin.water_kind = "fresh"
        self.call(CmdEmpty(), "skin", caller=self.char1)
        self.assert_read("upends the waterskin and lets it run out.")

    def _bucket_and_skin(self):
        bucket, skin = spawn("leather_bucket", "waterskin")
        bucket.location = skin.location = self.char1
        bucket.charges = 20
        return skin

    def test_pour(self):
        self._bucket_and_skin()
        self.call(CmdPour(), "bucket into skin", caller=self.char1)
        self.assert_read("pours from the leather bucket into the waterskin.")

    def test_a_vessel_splits_as_it_is_poured_into(self):  # a possessive
        self._bucket_and_skin().condition = 0
        self.call(CmdPour(), "bucket into skin", caller=self.char1)
        rest = "worn waterskin splits apart."
        self.assert_read(rest, stranger=f"A weathered woman's {rest}",
                         recogniser=f"{SEEN_BY_LABEL}'s {rest}")


class TestForaging(_Readers, EvenniaCommandTest):
    def test_forage(self):  # foraging_commands.py:171
        node = create_object("typeclasses.resources.ResourceNode", key="test tree",
                             location=self.room1)
        node.yield_prototype = "stick"
        node.max_yield = node.available = 6
        self.call(CmdForage(), "test tree", "You forage", caller=self.char1)
        self.assert_read("forages from the test tree.")

    def _skin_at_the_spring(self):
        spawn("spring")[0].location = self.room1
        skin = spawn("waterskin")[0]
        skin.location = self.char1
        skin.charges = 0
        return skin

    def test_a_vessel_splits(self):  # :240, a possessive
        skin = self._skin_at_the_spring()
        skin.condition = 0
        self.call(CmdRefill(), "skin", "You dip the waterskin in, but", caller=self.char1)
        self.assertFalse(skin.pk)  # receipt: the split branch ran
        rest = "waterskin falls apart at the water's edge."
        self.assert_read(rest, stranger=f"A weathered woman's {rest}",
                         recogniser=f"{SEEN_BY_LABEL}'s {rest}")

    def test_refill(self):  # :255
        self._skin_at_the_spring()
        self.call(CmdRefill(), "skin", "You fill the", caller=self.char1)
        self.assert_read("refills the waterskin at the water's edge.")


@override_settings(TREASURY_DBREF="")
class TestWork(_Readers, WorkTestBase):
    def setUp(self):
        super().setUp()
        override = override_settings(TREASURY_DBREF=self.treasury.dbref)
        override.enable()
        self.addCleanup(override.disable)

    def test_begin_and_done(self):  # work_commands.py:609, :468
        self.call(CmdWork(), "sweep", caller=self.char1)
        self.assert_read(TEMPLE_TASKS["sweep"]["begin_room"])
        _finish_task(self.char1, "sweep", _marker_of(self.char1))
        self.assert_read(TEMPLE_TASKS["sweep"]["done_room"])


class TestCraft(_Readers, CraftFixtureMixin, EvenniaCommandTest):
    def test_craft(self):  # crafting_commands.py:280
        self.give_fibres(self.char1)
        self.assertIsNotNone(self.start_craft())  # receipt: a craft started
        self.assert_read("begins to craft something.")


class TestHarvest(_Readers, EvenniaCommandTest):
    def _harvest(self, result, success):
        create_object("typeclasses.corpse.Corpse", key="testcarcass", location=self.room1)
        outcome = {"success": success, "result": result, "crit_score": 0}
        with mock.patch("commands.hunting_commands.skill_check", return_value=outcome):
            self.call(CmdHarvest(), "meat from testcarcass", caller=self.char1)

    def _read_starting(self, fragment):
        for reader, name in ((self.char3, "A weathered woman"), (self.char4, SEEN_BY_LABEL)):
            with self.subTest(reader=reader.key):
                read = [line for line in self.lines(reader) if fragment in line]
                self.assertEqual(len(read), 1, read)
                self.assertTrue(read[0].startswith(f"{name} {fragment}"), read[0])
                self.assertNotIn("Char", read[0])

    def test_a_success(self):  # hunting_commands.py:338
        self._harvest("success", True)
        self._read_starting("harvests meat from ")

    def test_a_botch(self):  # :347
        self._harvest("fumble", False)
        self._read_starting("botches the harvest, ruining part of ")


class TestPay(_Readers, SecondSessionMixin, LedgerIsolationMixin, EvenniaCommandTest):
    def test_two_characters_each_as_the_reader_knows_them(self):  # currency_commands.py:324
        self.char1.currency.add(1_000, source="admin_correction")
        self.call(CmdPay(), f"5 silver to {shown(self.char2)}", caller=self.char1)
        self.assert_read(
            "some coin.",
            stranger=f"A weathered woman hands {shown(self.char2)} some coin.",
            recogniser=f"{SEEN_BY_LABEL} hands {PAYEE_LABEL} some coin.",
        )


# ---------------------------------------------------------------------------
# NM-T10: the typeclasses' room messages
# ---------------------------------------------------------------------------


class _Timers:
    """No timer is scheduled: each tick is called by hand."""

    def setUp(self):
        super().setUp()
        for target in ("world.timed_actions.delay", "typeclasses.characters.delay"):
            patcher = mock.patch(target)
            patcher.start()
            self.addCleanup(patcher.stop)


class TestRest(_Timers, _Readers, EvenniaCommandTest):
    def setUp(self):
        super().setUp()
        self.char1.traits.fatigue.current = 50

    def test_settles_down(self):  # Character.start_resting
        self.call(CmdRest(), "", "You settle down to rest.", caller=self.char1)
        self.assert_read("settles down to rest.")

    def test_gets_up_rested(self):  # _rest_tick, sleep.REST_DONE_ROOM
        self.call(CmdRest(), "", caller=self.char1)
        fatigue = self.char1.traits.fatigue
        fatigue.current = fatigue.max
        _rest_tick(self.char1, _marker_of(self.char1))
        self.assert_read("gets up, moving more easily.")

    def test_gets_up(self):  # _announce_getting_up, through the toggle
        self.call(CmdRest(), "", caller=self.char1)
        self.call(CmdRest(), "", "You stop resting.", caller=self.char1)
        self.assert_read("gets up.")


class TestCollapse(_Timers, _Readers, EvenniaCommandTest):
    def test_falls(self):  # Character.collapse, fatigue.FALL_ROOM
        self.char1.collapse()
        self.assertTrue(self.char1.db.collapsed)  # receipt: the fall ran
        self.assert_read("sways and goes down where they stand.")

    def test_wakes(self):  # _collapse_tick, fatigue.WAKE_ROOM
        self.char1.collapse()
        marker = _marker_of(self.char1)
        self.char1.traits.fatigue.current = fatigue_rules.COLLAPSE_WAKE_AT
        _collapse_tick(self.char1, marker)
        self.assertFalse(self.char1.db.collapsed)  # receipt: the wake ran
        self.assert_read("stirs and gets slowly up.")


class TestCreatureFelled(_Readers, EvenniaCommandTest):
    def test_the_killer(self):  # Creature.at_death
        hare = create_object("typeclasses.creatures.Creature", key="testhare",
                             location=self.room1)
        hare.at_death(killer=self.char1, how=creature_wounds.HOW_HUNT)
        self.assert_read("fells the testhare.")


class TestABodyInASentence(_Readers, EvenniaCommandTest):
    """`name_in_sentence` and `names.InSentence` (ML-T4, MLD11)."""

    def hare(self):
        return create_object("typeclasses.creatures.Creature", key="testhare",
                             location=self.room1)

    def names_read(self, body):
        return {reader.key: body.name_in_sentence(reader)
                for reader in (self.char3, self.char4)}

    def test_a_creature_takes_the_article(self):
        self.assertEqual(self.names_read(self.hare()),
                         {"Char3": "the testhare", "Char4": "the testhare"})

    def test_a_statue_takes_the_article_outside_its_colour(self):
        self.assertTrue(self.char2.is_statue)  # receipt: no session
        self.assertEqual(self.names_read(self.char2), {
            "Char3": "the |wstone statue of a broad-shouldered man|n",
            "Char4": "the |wstone statue of bob|n",
        })

    def test_a_living_character_takes_none(self):
        self.assertFalse(self.char1.is_statue)  # receipt: its session
        self.assertEqual(self.names_read(self.char1),
                         {"Char3": "a weathered woman", "Char4": LABEL})

    def test_the_wrapper_answers_for_its_body(self):
        hare = self.hare()
        wrapped = names.InSentence(hare)
        self.assertEqual(
            (wrapped.get_display_name(self.char3), hasattr(wrapped, "gender"),
             names.InSentence(self.char1).gender, wrapped == hare,
             wrapped == names.InSentence(hare), wrapped == self.char1,
             hash(wrapped) == hash(hare)),
            ("the testhare", False, "plural", True, True, False, True),
        )

    def test_a_statue_opening_a_line_takes_the_capital(self):
        # Why the article stands outside the colour: `$You()` capitalises
        # the name's first character (funcparser.py:1274).
        self.room1.msg_contents("$You(body) stands grey and still.",
                                mapping={"body": names.InSentence(self.char2)})
        for reader, expected in (
                (self.char3, "The stone statue of a broad-shouldered man stands grey and still."),
                (self.char4, "The stone statue of bob stands grey and still.")):
            with self.subTest(reader=reader.key):
                self.assertIn(expected, self.lines(reader))


class TestMoveLines(_Readers, EvenniaCommandTest):
    """Evennia's move lines through `$You()` (NM-T10 lock 1 A)."""

    def _read_starting(self, fragment):
        for reader, name in ((self.char3, "A weathered woman"), (self.char4, SEEN_BY_LABEL)):
            with self.subTest(reader=reader.key):
                read = [line for line in self.lines(reader) if fragment in line]
                self.assertEqual(len(read), 1, read)
                self.assertTrue(read[0].startswith(f"{name} {fragment}"), read[0])
                self.assertNotIn("Char", read[0])

    def test_leaving(self):  # Character.announce_move_from
        self.assertTrue(self.char1.move_to(self.room2))
        self._read_starting("is leaving ")

    def test_arriving(self):  # Character.announce_move_to
        self.char1.move_to(self.room2, quiet=True)
        self.assertTrue(self.char1.move_to(self.room1))
        self._read_starting("arrives to ")

    def test_a_message_given_is_kept(self):
        self.char1.announce_move_from(self.room2, msg="$You() slips out.")
        self._read_starting("slips out.")

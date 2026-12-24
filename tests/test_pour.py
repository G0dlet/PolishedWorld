"""
`pour <vessel> into <vessel>` (Water Vessels Decomposition VS-T4; VSD6).

Water moves between two carried vessels, as much as fits. Each class names
the mistake it presses on:

    TestWhatMoves        more is moved than there is or than there is room
                         for, or the kind of water is lost on the way or left
                         behind on a vessel poured dry.
    TestTheWear          the bucket is a free refill: the vessel filled does
                         not wear, or the wrong one does, or a skin filled by
                         pouring outlives one filled at a source.
    TestARefusal         water is lost, mixed or worn for by a `pour` that
                         should have done nothing.
    TestTheWords         a refusal does not say why, or a malformed command
                         does something.
    TestWhoSees          the room is not told, or a line is written for water
                         that is free.

The vessels are the spawned prototypes, so their names and capacities are
the ones players meet.

    evennia test --settings settings.py tests.test_pour
"""

from unittest import mock

from evennia import create_object
from evennia.prototypes.spawner import spawn
from evennia.utils.test_resources import EvenniaCommandTest

from commands.consumption_commands import CmdPour
from world import fatigue


class _PourBase(EvenniaCommandTest):
    """A full bucket (20), a leather waterskin (8) and a gourd (5), carried."""

    character_typeclass = "typeclasses.characters.Character"

    def setUp(self):
        super().setUp()
        self.bucket = self.carry("leather_bucket", 20)
        self.skin = self.carry("leather_waterskin", 0)
        self.gourd = self.carry("waterskin", 0)

    def carry(self, prototype, charges=0, kind="fresh"):
        vessel = spawn(prototype)[0]
        vessel.location = self.char1
        vessel.charges = charges
        vessel.water_kind = kind if charges else None
        return vessel

    def pour(self, args):
        return self.call(CmdPour(), args, caller=self.char1)

    def held(self, *vessels):
        return tuple(vessel.charges for vessel in vessels)


class TestWhatMoves(_PourBase):

    def test_as_much_as_there_is_room_for(self):
        self.skin.charges, self.skin.water_kind = 3, "fresh"
        self.assertEqual(
            self.pour("bucket into leather skin"),
            "You pour from the leather bucket into the leather waterskin until it is full.")
        self.assertEqual(self.held(self.bucket, self.skin), (15, 8))
        self.assertEqual(self.bucket.held_kind(), "fresh")

    def test_all_there_is_when_there_is_room_for_more(self):
        self.gourd.charges, self.gourd.water_kind = 2, "fresh"
        self.assertEqual(
            self.pour("waterskin into leather skin"),
            "You pour from the waterskin into the leather waterskin. The waterskin runs dry.")
        self.assertEqual(self.held(self.gourd, self.skin), (0, 2))

    def test_the_last_of_one_that_fills_the_other(self):
        self.bucket.charges = 8
        self.assertEqual(
            self.pour("bucket into leather skin"),
            "You pour from the leather bucket into the leather waterskin until it is full. "
            "The leather bucket runs dry.")
        self.assertEqual(self.held(self.bucket, self.skin), (0, 8))

    def test_the_kind_goes_with_the_water(self):
        self.bucket.charges, self.bucket.water_kind = 5, "brine"
        self.pour("bucket into leather skin")
        self.assertEqual(self.skin.held_kind(), "brine")
        # The stored field, not held_kind(), which hides a kind left behind.
        self.assertIsNone(self.bucket.water_kind)

    def test_a_vessel_filled_before_kinds_were_stored_pours_fresh(self):
        self.bucket.attributes.remove("water_kind")
        self.pour("bucket into leather skin")
        self.assertEqual(self.skin.water_kind, "fresh")

    def test_a_skin_into_the_bucket_and_a_bucket_into_a_bucket(self):
        self.skin.charges, self.skin.water_kind = 8, "fresh"
        self.bucket.charges = 4
        self.pour("leather skin into bucket")
        self.assertEqual(self.held(self.skin, self.bucket), (0, 12))
        other = self.carry("leather_bucket")
        self.assertIs(self.char1.contents[-1], other)
        self.pour("1-bucket into 2-bucket")
        self.assertEqual(self.held(self.bucket, other), (0, 12))


class TestTheWear(_PourBase):

    def test_the_vessel_filled_wears_as_at_a_source_and_the_other_nothing(self):
        self.bucket.condition = self.skin.condition = 80
        self.pour("bucket into leather skin")
        self.assertEqual((self.bucket.condition, self.skin.condition), (80, 72))

    def test_topping_up_wears_as_a_whole_fill(self):
        # `refill` does the same; one rule for one act (VSD6).
        self.skin.charges, self.skin.water_kind, self.skin.condition = 7, "fresh", 80
        self.pour("bucket into leather skin")
        self.assertEqual(self.skin.condition, 72)

    def test_a_skin_filled_by_pouring_lasts_no_longer_than_at_a_source(self):
        # 80 is a serviceable make: ten fills, and it splits on the eleventh,
        # as tests/test_water.py has it for a dip at the spring.
        self.skin.condition = 80
        for fill in range(10):
            with self.subTest(fill=fill):
                self.skin.charges, self.bucket.charges = 0, 20
                self.pour("bucket into leather skin")
                self.assertEqual(self.skin.charges, 8)
        self.assertTrue(self.skin.pk)
        self.skin.charges = 0
        self.pour("bucket into leather skin")
        self.assertFalse(self.skin.pk)


class TestARefusal(_PourBase):

    def refused(self, args, line):
        """`args` answers `line`, and no vessel is changed in any way."""
        vessels = [self.bucket, self.skin, self.gourd]
        before = [(v.charges, v.water_kind, v.condition, v.location) for v in vessels]
        self.assertEqual(self.pour(args), line)
        self.assertEqual(
            [(v.charges, v.water_kind, v.condition, v.location) for v in vessels], before)

    def test_unlike_kinds_do_not_mix_either_way(self):
        self.skin.charges, self.skin.water_kind = 2, "brine"
        self.refused("bucket into leather skin",
                     "The leather waterskin holds brine. Empty it first.")
        self.refused("leather skin into bucket",
                     "The leather bucket holds fresh water. Empty it first.")

    def test_a_full_vessel_is_not_worn(self):
        self.skin.charges, self.skin.water_kind = 8, "fresh"
        self.refused("bucket into leather skin", "The leather waterskin is already full.")

    def test_an_empty_vessel_has_nothing_to_pour(self):
        self.refused("leather skin into bucket", "The leather waterskin is empty.")

    def test_a_vessel_is_not_poured_into_itself(self):
        self.refused("bucket into bucket", "You can't pour the leather bucket into itself.")

    def test_only_vessels_that_are_carried(self):
        self.skin.location = self.room1
        self.refused("bucket into leather skin", "Could not find 'leather skin'.")
        self.skin.location = self.char1
        self.bucket.location = self.room1
        self.refused("bucket into leather skin", "Could not find 'bucket'.")

    def test_only_vessels(self):
        create_object("typeclasses.objects.Object", key="testrock", location=self.char1)
        self.refused("testrock into leather skin", "You can't pour from the testrock.")
        self.refused("bucket into testrock", "You can't pour water into the testrock.")

    def test_a_vessel_that_cannot_be_refilled_is_neither(self):
        self.gourd.refillable = False
        self.refused("waterskin into bucket", "You can't pour from the waterskin.")
        self.refused("bucket into waterskin", "You can't pour water into the waterskin.")

    def test_a_spent_vessel_splits_and_the_water_stays_where_it_was(self):
        self.skin.condition = 0
        self.assertEqual(
            self.pour("bucket into leather skin"),
            "The worn leather waterskin splits apart as you pour, ruined beyond use. "
            "The water stays in the leather bucket.")
        self.assertFalse(self.skin.pk)
        self.assertEqual((self.bucket.charges, self.bucket.held_kind()), (20, "fresh"))

    def test_a_spent_vessel_that_is_not_filled_does_not_split(self):
        # Full, or holding another kind: nothing is poured, so nothing gives.
        self.skin.condition = 0
        self.skin.charges, self.skin.water_kind = 8, "fresh"
        self.refused("bucket into leather skin", "The leather waterskin is already full.")
        self.skin.charges, self.skin.water_kind = 2, "brine"
        self.refused("bucket into leather skin",
                     "The leather waterskin holds brine. Empty it first.")
        self.assertTrue(self.skin.pk)

    def test_a_collapsed_character_cannot(self):
        self.char1.db.collapsed = True
        self.refused("bucket into leather skin", fatigue.CANNOT_HANDLE)


class TestTheWords(_PourBase):

    def test_what_is_missing_is_asked_for(self):
        for args, line in (
                ("", "Pour what into what?"),
                ("into leather skin", "Pour what into what?"),
                ("bucket", "Pour the leather bucket into what? To pour it out, use 'empty'."),
                ("bucket into", "Pour the leather bucket into what? To pour it out, "
                                "use 'empty'.")):
            with self.subTest(args=args):
                self.assertEqual(self.pour(args), line)
                self.assertEqual(self.held(self.bucket, self.skin), (20, 0))

    def test_in_is_read_as_into(self):
        self.pour("bucket in leather skin")
        self.assertEqual(self.held(self.bucket, self.skin), (12, 8))

    def test_a_name_two_vessels_share_is_asked_about(self):
        out = self.pour("bucket into skin")
        self.assertIn("More than one match for 'skin'", out)
        self.assertEqual(self.held(self.bucket, self.skin, self.gourd), (20, 0, 0))


class TestWhoSees(_PourBase):

    def heard(self, args):
        with mock.patch.object(self.char2, "msg") as heard:
            self.pour(args)
        return " ".join(str(call) for call in heard.call_args_list)

    def test_the_room_is_told(self):
        self.assertIn("pours from the leather bucket into the leather waterskin.",
                      self.heard("bucket into leather skin"))

    def test_the_room_is_told_of_a_vessel_that_splits(self):
        self.skin.condition = 0
        self.assertIn("leather waterskin splits apart.", self.heard("bucket into leather skin"))

    def test_no_activity_line_and_no_push(self):
        with mock.patch("world.activity_log.record") as record, \
                mock.patch("world.client_state.push") as push:
            self.pour("bucket into leather skin")
        self.assertEqual(self.skin.charges, 8)   # receipt: it was poured
        record.assert_not_called()
        push.assert_not_called()

    def test_it_is_a_players_command(self):
        self.assertIn("pour", [cmd.key for cmd in self.char1.cmdset.current.commands])

"""
The tent, pitched and taken down. Shelter, Task RO-T5
(docs/PolishedWorld_Shelter_Decomposition.md, ROD5, ROD6, OQ-RO6).

WHY THIS MODULE EXISTS
----------------------
A tent was a thing with no use. It is pitched where one stands, keeps rain and
snow off four, and is taken down again by whoever pitched it. Unlike a lean-to
it is somebody's: one place is always the pitcher's, and the others are for
those the pitcher has invited.

WHAT EACH TEST PUTS PRESSURE ON
-------------------------------
- Half a minute in the timed slot, with everything asked again at the end: the
  roof, and that the very tent is still in hand. Broken off, it is in hand.
- What stands is told by one stamp on the tent, stored, which any move takes
  off: a tent that lies about or is carried shelters nobody.
- `get` lifts no pitched tent, a superuser's neither.
- Who takes it down: the pitcher, though they have been away; anyone once the
  pitcher is no more; and whoever has one of their own there takes that one.
- Too much to carry: it stays up, with its guests.
- The places: the pitcher's is kept while they are away, a stranger gets none,
  an invitation outlives a reload and ends with the pitching, and whoever has a
  place kept for them leaves the lean-to to others.
- A fire beside it goes out as it is taken down in the rain, in the order the
  room can follow.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_tent
"""

from unittest import mock

from evennia import create_object
from evennia.prototypes.spawner import spawn
from evennia.utils.test_resources import EvenniaCommandTest

from tests.test_fire import RAIN_TAKES_IT
from tests.test_fire_under_shelter import _Camp
from tests.test_fire_warmth import VERY_COLD
from tests.test_lean_to import ROOFED
from tests.test_lean_to_wear import _Worn
from typeclasses import shelter
from world import decay, fight, thermal, timed_actions

BEGUN = "You begin to pitch a tent."
STANDS = "You draw the last line taut, and the tent stands."
BROKEN_OFF = "You leave the tent unpitched."
NO_TENT = "You have no tent at hand to pitch. One that is packed away must be taken out first."
GONE = "You no longer have the tent."
FAILED = "The tent will not stand. You still have it."
ALONE = "Type pitch tent on its own."
NOT_TAKEN = "The tent is pitched. It must be taken down first."

DOWN = "You take down the tent."
NONE_HERE = "No tent is pitched here."
NOT_YOURS = "Only the one who pitched a tent can take it down."
DOWN_ALONE = "Type take down tent on its own."
NO_MORE = "You cannot carry any more."
STAYS_UP = "The tent stays up."

WHOM = "Invite whom? Type invite <name>."
NO_TENT_OF_YOURS = "You have no tent pitched here."
YOURSELF = "You have a place in it already."
NOBODY = "You can only invite people."

LOOSE, PITCHED = "a tent", "a pitched tent"


class _Pitch(_Worn):
    """char1 in the field in the rain, with a player."""

    def other(self):
        """char2 beside char1, by a description that is nobody else's."""
        char = super().other()
        char.sdesc.add("a tall woman")
        return char

    def tent(self, by=None, room=None):
        """A tent in the field, pitched by `by`, or loose there if by nobody."""
        (thing,) = spawn("tent")
        if by is None:
            thing.location = room or self.field
            return thing
        thing.location = by
        self.assertTrue(thing.pitch(by))
        return thing

    def packed(self):
        """A tent in char1's hands."""
        (thing,) = self.give("tent")
        return thing

    def pitching(self):
        """char1 begins to pitch; the call that is scheduled, or None."""
        self.delay.reset_mock()
        self.type("pitch tent")
        return self.delay.call_args

    def listed(self):
        """What the room's look says lies in the field."""
        return next((line for line in self.type("look") if line.startswith("You see:")), "")

    def assertLoose(self, thing, where):
        self.assertIs(thing.location, where)
        self.assertFalse(thing.stands)


class TestPitching(_Pitch, EvenniaCommandTest):
    def test_half_a_minute(self):
        thing = self.packed()
        call = self.pitching()
        self.assertEqual(self.lines, [BEGUN])
        self.assertEqual(call.args[0], 30)
        self.assertLoose(thing, self.char1)
        self.assertEqual(self.finish(call), [STANDS])
        self.assertIs(thing.location, self.field)
        self.assertTrue(thing.stands)
        self.assertIsNone(timed_actions.is_busy(self.char1))

    def test_what_the_room_reads(self):
        lines = self.heard_by(self.other())
        self.packed()
        self.finish(self.pitching())
        self.assertEqual(len(lines), 2)
        self.assertTrue(lines[0].endswith(" begins to pitch a tent."), lines)
        self.assertTrue(
            lines[1].endswith(" draws the last line taut, and the tent stands."), lines)

    def test_beside_a_lean_to_and_another_tent(self):
        self.lean_to()
        self.tent(by=self.other())
        self.packed()
        self.assertEqual(self.finish(self.pitching()), [STANDS])
        self.assertEqual(len(shelter.stands_in(self.field)), 3)


class TestRefused(_Pitch, EvenniaCommandTest):
    def assertRefused(self, line, command="pitch tent"):
        self.delay.reset_mock()
        self.assertEqual(self.type(command), [line] if line else [])
        self.delay.assert_not_called()
        self.assertIsNone(timed_actions.is_busy(self.char1))

    def test_with_no_tent(self):
        self.assertRefused(NO_TENT)

    def test_one_on_the_ground_or_in_a_sack_is_not_at_hand(self):
        thing = self.tent()
        self.assertRefused(NO_TENT)
        (sack,) = self.give("sack")
        thing.location = sack
        self.assertRefused(NO_TENT)

    def test_under_a_roof(self):
        self.packed()
        self.char1.location = self.cellar
        self.assertRefused(ROOFED)

    def test_words_after_the_command(self):
        self.packed()
        self.assertRefused(ALONE, "pitch tent here")

    def test_a_body_that_can_do_nothing(self):
        self.packed()
        with mock.patch.object(self.char1, "refuse_if_collapsed", return_value=True):
            self.assertRefused(None)
        with mock.patch("world.wounds.out_of_the_fight", return_value=True):
            self.assertRefused("You are bleeding too fast for that.")

    def test_a_body_that_is_busy(self):
        self.packed()
        self.pitching()
        self.assertIsNone(self.pitching())
        self.assertEqual(self.lines, ["You are already pitching a tent."])


class TestBrokenOff(_Pitch, EvenniaCommandTest):
    def setUp(self):
        super().setUp()
        self.thing = self.packed()
        self.call_ = self.pitching()
        self.assertIsNotNone(self.call_)                        # receipt
        self.lines.clear()

    def assertNothingCame(self):
        self.assertIsNone(timed_actions.is_busy(self.char1))
        self.assertEqual(self.finish(self.call_), [])
        self.assertLoose(self.thing, self.char1)

    def test_a_walk(self):
        self.char1.move_to(self.cellar)
        self.assertIn(BROKEN_OFF, self.lines)
        self.assertNothingCame()

    def test_stop(self):
        self.assertEqual(self.type("stop"), [BROKEN_OFF])
        self.assertNothingCame()

    def test_a_blow(self):
        fight._surprise(self.char1, fight.EVADE)
        self.assertIn(BROKEN_OFF, self.lines)
        self.assertNothingCame()

    def test_a_logout(self):
        with mock.patch.object(self.char1.sessions, "count", return_value=0):
            self.assertEqual(self.finish(self.call_), [])
        self.assertNothingCame()


class TestWhatChangedMeanwhile(_Pitch, EvenniaCommandTest):
    def setUp(self):
        super().setUp()
        self.thing = self.packed()
        self.call_ = self.pitching()

    def test_it_was_given_away(self):
        self.thing.location = self.other()
        self.assertEqual(self.finish(self.call_), [GONE])
        self.assertLoose(self.thing, self.char2)

    def test_it_was_dropped(self):
        self.type("drop tent")
        self.assertEqual(self.finish(self.call_), [GONE])
        self.assertLoose(self.thing, self.field)

    def test_it_is_no_more(self):
        self.thing.delete()
        self.assertEqual(self.finish(self.call_), [GONE])

    def test_another_in_hand_is_not_the_one(self):
        self.thing.location = self.other()
        second = self.packed()
        self.assertEqual(self.finish(self.call_), [GONE])
        self.assertLoose(second, self.char1)

    def test_the_room_has_got_a_roof(self):
        self.field.db.is_indoor = True
        self.assertEqual(self.finish(self.call_), [ROOFED])
        self.assertLoose(self.thing, self.char1)

    def test_a_fault_leaves_it_in_hand(self):
        with mock.patch("typeclasses.shelter.decay.counter", side_effect=RuntimeError), \
                mock.patch("commands.shelter_commands.logger.log_trace") as logged:
            self.assertEqual(self.finish(self.call_), [FAILED])
        logged.assert_called_once()
        self.assertLoose(self.thing, self.char1)
        self.assertIsNone(timed_actions.is_busy(self.char1))

    def test_a_room_that_will_not_have_it(self):
        with mock.patch.object(self.field, "at_pre_object_receive", return_value=False):
            self.assertEqual(self.finish(self.call_), [FAILED])
        self.assertLoose(self.thing, self.char1)


class TestItStands(_Pitch, EvenniaCommandTest):
    def test_get_does_not_lift_it(self):
        thing = self.tent(by=self.char1)
        self.assertFalse(self.char1.is_superuser)               # receipt
        self.assertEqual(self.type("get tent"), [NOT_TAKEN])
        self.char1.locks.lock_bypass = True                     # as a superuser's
        self.assertTrue(thing.access(self.char1, "nothing_has_this"))        # receipt
        self.assertEqual(self.type("get tent"), [NOT_TAKEN])
        self.assertIs(thing.location, self.field)
        self.assertTrue(thing.stands)

    def test_get_lifts_a_loose_one(self):
        thing = self.tent()
        self.type("get tent")
        self.assertIs(thing.location, self.char1)

    def test_the_room_lists_it_as_what_it_is(self):
        thing = self.tent()
        self.assertIn(LOOSE, self.listed())
        thing.location = self.char1
        thing.pitch(self.char1)
        self.assertIn(PITCHED, self.listed())
        thing.take_down(self.char1)
        self.assertNotIn("tent", self.listed())

    def test_it_is_found_by_either_name_while_it_stands(self):
        thing = self.tent(by=self.char1)
        for name in ("tent", "pitched tent", "four-person tent"):
            with self.subTest(name=name):
                self.assertIs(self.char1.search(name, quiet=True)[0], thing)
        thing.take_down(self.char1)
        self.assertEqual(self.char1.search("pitched tent", quiet=True), [])
        self.assertEqual(self.char1.search("tent", quiet=True), [thing])

    def test_a_look_says_whose_it_is(self):
        thing = self.tent(by=self.char1)
        self.assertIn("You pitched it, and say who may shelter in it.",
                      " ".join(self.type("look tent")))
        thing.take_down(self.char1)
        self.assertFalse([line for line in self.type("look tent") if "pitched it" in line])
        self.assertIn("Condition: 100%", self.lines)
        thing.delete()

        self.other()
        theirs = self.tent(by=self.char2)
        name = self.char2.living_name(self.char1)
        line = f"{name[0].upper()}{name[1:]} pitched it, and you are not invited."
        self.assertIn(line, " ".join(self.type("look tent")))
        with mock.patch.object(self.char2.sessions, "count", return_value=0):
            self.assertTrue(self.char2.is_statue)               # receipt
            self.assertIn(line, " ".join(self.type("look tent")))
        self.char2.delete()
        self.assertIn("Whoever pitched it is gone. Anyone may shelter in it, or take it down.",
                      " ".join(self.type("look tent")))
        self.assertTrue(theirs.stands)

    def test_the_stamp_is_stored(self):
        thing = self.tent(by=self.char1)
        thing.invite(self.char2)
        thing.attributes.reset_cache()
        thing.nattributes.clear()
        self.assertTrue(thing.stands)
        self.assertEqual(thing.pitcher, self.char1)
        self.assertTrue(thing.keeps_for(self.char2))

    def test_the_weathers_counter_is_noted(self):
        with mock.patch("typeclasses.shelter.decay.counter", return_value=17.5) as counter:
            thing = self.tent(by=self.char1)
        counter.assert_called_once_with(decay.EXPOSED)
        self.assertEqual(thing.attributes.get(shelter.PITCHED_ATTR)["exposed"], 17.5)
        self.assertFalse(thing.attributes.has(decay.RECORD_ATTR))

    def test_a_loose_one_shelters_nobody(self):
        thing = self.tent()
        self.assertIsNone(shelter.over(self.char1))
        self.assertEqual(self.after(), 10)
        thing.location = self.char1
        self.assertIsNone(shelter.over(self.char1))

    def test_whatever_moves_it_unpitches_it(self):
        thing = self.tent(by=self.char1)
        self.assertTrue(thing.move_to(self.cellar, quiet=True, move_type="teleport"))
        self.assertLoose(thing, self.cellar)
        self.assertEqual(thing.get_display_name(self.char1), "tent")


class TestTakenDown(_Pitch, EvenniaCommandTest):
    def test_at_once_and_back_in_hand(self):
        thing = self.tent(by=self.char1)
        self.delay.reset_mock()
        self.assertEqual(self.type("take down tent"), [DOWN])
        self.delay.assert_not_called()
        self.assertLoose(thing, self.char1)

    def test_the_other_way_to_write_it(self):
        thing = self.tent(by=self.char1)
        self.assertEqual(self.type("take tent down"), [DOWN])
        self.assertLoose(thing, self.char1)

    def test_what_the_room_reads(self):
        lines = self.heard_by(self.other())
        self.tent(by=self.char1)
        self.type("take down tent")
        self.assertEqual(len(lines), 1)
        self.assertTrue(lines[0].endswith(" takes down the tent."), lines)

    def test_nobody_elses(self):
        thing = self.tent(by=self.other())
        thing.invite(self.char1)
        self.assertEqual(self.type("take down tent"), [NOT_YOURS])
        with mock.patch.object(self.char2.sessions, "count", return_value=0):
            self.assertEqual(self.type("take down tent"), [NOT_YOURS])
        self.assertTrue(thing.stands)

    def test_ones_own_after_an_absence(self):
        thing = self.tent(by=self.char1)
        self.char1.location = self.cellar
        self.assertEqual(self.type("take down tent"), [NONE_HERE])
        self.char1.location = self.field
        thing.attributes.reset_cache()
        self.assertEqual(self.type("take down tent"), [DOWN])

    def test_anyones_when_the_pitcher_is_no_more(self):
        thing = self.tent(by=self.other())
        self.char2.delete()
        self.assertEqual(self.type("take down tent"), [DOWN])
        self.assertLoose(thing, self.char1)

    def test_ones_own_before_any_other(self):
        nobodys = self.tent(by=self.player("Gone"))
        nobodys.pitcher.delete()
        theirs, mine = self.tent(by=self.other()), self.tent(by=self.char1)
        self.assertEqual(self.type("take down tent"), [DOWN])
        self.assertEqual((theirs.stands, nobodys.stands, mine.stands), (True, True, False))
        self.assertEqual(self.type("take down tent"), [DOWN])
        self.assertEqual((theirs.stands, nobodys.stands), (True, False))
        self.assertEqual(self.type("take down tent"), [NOT_YOURS])

    def test_where_none_is_pitched(self):
        self.lean_to()
        self.assertEqual(self.type("take down tent"), [NONE_HERE])
        self.tent()
        self.assertEqual(self.type("take down tent"), [NONE_HERE])

    def test_too_much_to_carry(self):
        thing = self.tent(by=self.char1)
        thing.invite(self.char2)
        create_object("typeclasses.objects.Object", key="lead", location=self.char1,
                      attributes=[("enc", 2 * self.char1.enc_limit)])
        self.assertEqual(self.type("take down tent"), [NO_MORE, STAYS_UP])
        self.assertIs(thing.location, self.field)
        self.assertTrue(thing.stands)
        self.assertTrue(thing.keeps_for(self.char2))

    def test_refused(self):
        thing = self.tent(by=self.char1)
        self.assertEqual(self.type("take down tent now"), [DOWN_ALONE])
        with mock.patch.object(self.char1, "refuse_if_collapsed", return_value=True):
            self.assertEqual(self.type("take down tent"), [])
        with mock.patch("world.wounds.out_of_the_fight", return_value=True):
            self.assertEqual(self.type("take down tent"), ["You are bleeding too fast for that."])
        self.assertTrue(thing.stands)

    def test_pitched_again_nobody_is_invited_or_under_it(self):
        thing = self.tent(by=self.char1)
        guest = self.player("Guest")
        thing.invite(guest)
        self.assertIs(shelter.over(guest), thing)
        thing.take_down(self.char1)
        self.assertTrue(thing.pitch(self.char1))
        self.assertIsNone(shelter.over(guest))
        self.assertEqual(thing.under(), [])


class TestThePlaces(_Pitch, EvenniaCommandTest):
    def test_the_pitcher_is_dry_and_a_stranger_is_not(self):
        self.tent(by=self.char1)
        self.assertEqual(self.after(), 4)
        self.assertIsNone(shelter.over(self.player("Stranger")))

    def test_three_guests_and_the_place_that_is_kept(self):
        thing = self.tent(by=self.char1)
        self.char1.location = self.cellar
        guests = [self.player(f"Guest{n}") for n in range(4)]
        for guest in guests:
            thing.invite(guest)
        self.assertEqual([shelter.over(guest) for guest in guests], [thing, thing, thing, None])
        self.char1.location = self.field
        self.assertIs(shelter.over(self.char1), thing)
        self.assertEqual(len(thing.under()), 4)
        self.assertIsNone(shelter.over(guests[3]))
        guests[0].location = self.cellar
        self.assertIs(shelter.over(guests[3]), thing)

    def test_three_guests_beside_the_pitcher(self):
        thing = self.tent(by=self.char1)
        self.assertIs(shelter.over(self.char1), thing)
        guests = [self.player(f"Guest{n}") for n in range(4)]
        for guest in guests:
            thing.invite(guest)
        self.assertEqual([shelter.over(guest) for guest in guests], [thing, thing, thing, None])

    def test_two_tents_hold_eight(self):
        hosts = [self.char1, self.other()]
        tents = [self.tent(by=host) for host in hosts]
        guests = [self.player(f"Guest{n}") for n in range(7)]
        for guest in guests:
            for thing in tents:
                thing.invite(guest)
        dry = [body for body in [*guests, *hosts] if shelter.over(body)]
        self.assertEqual(len(dry), 8)
        self.assertEqual([len(thing.under()) for thing in tents], [4, 4])

    def test_nobodys_tent_is_open_to_all(self):
        thing = self.tent(by=self.other())
        self.char2.delete()
        bodies = [self.char1, *(self.player(f"Stranger{n}") for n in range(4))]
        self.assertEqual([shelter.over(body) for body in bodies], [thing] * 4 + [None])

    def test_a_place_that_is_kept_comes_before_an_open_one(self):
        lean_to = self.lean_to()
        thing = self.tent(by=self.char1)
        guest = self.player("Guest")
        thing.invite(guest)
        self.assertEqual(shelter.stands_in(self.field), [lean_to, thing])    # receipt
        self.assertIs(shelter.over(self.char1), thing)
        self.assertIs(shelter.over(guest), thing)
        strangers = [self.player("One"), self.player("Two")]
        self.assertEqual([shelter.over(one) for one in strangers], [lean_to, lean_to])

    def test_who_has_a_place_elsewhere_keeps_it(self):
        lean_to = self.lean_to()
        self.assertIs(shelter.over(self.char1), lean_to)
        self.tent(by=self.char1)
        self.assertIs(shelter.over(self.char1), lean_to)


class TestInvited(_Pitch, EvenniaCommandTest):
    def test_the_guest_is_told_and_is_dry(self):
        lines = self.heard_by(self.other())
        thing = self.tent(by=self.char1)
        self.assertIsNone(shelter.over(self.char2))
        name = self.char2.get_display_name(self.char1)
        self.assertEqual(self.type(f"invite {name}"), [f"You invite {name} into the tent."])
        self.assertEqual(len(lines), 1)
        self.assertTrue(lines[0].endswith(" invites you into the tent."), lines)
        self.assertIs(shelter.over(self.char2), thing)
        lines.clear()
        self.assertEqual(self.type(f"invite {name}"),
                         [f"{name[0].upper()}{name[1:]} is already invited."])
        self.assertEqual(lines, [])
        self.assertEqual(len(thing.guests), 1)

    def test_what_a_third_reads(self):
        third = self.player("Third")
        lines = self.heard_by(third)
        self.other()
        self.tent(by=self.char1)
        name = self.char2.get_display_name(third)
        self.type(f"invite {self.char2.get_display_name(self.char1)}")
        self.assertEqual(len(lines), 1)
        self.assertTrue(lines[0].endswith(f" invites {name} into the tent."), lines)

    def test_into_every_tent_one_has_there(self):
        self.other()
        mine, second = self.tent(by=self.char1), self.tent(by=self.char1)
        theirs = self.tent(by=self.player("Third"))
        self.type(f"invite {self.char2.get_display_name(self.char1)}")
        self.assertEqual([thing.keeps_for(self.char2) for thing in (mine, second, theirs)],
                         [True, True, False])

    def test_one_who_sleeps_as_stone(self):
        self.char2.location = self.field
        self.assertTrue(self.char2.is_statue)                   # receipt
        thing = self.tent(by=self.char1)
        self.type(f"invite {self.char2.living_name(self.char1)}")
        self.assertTrue(thing.keeps_for(self.char2))

    def test_refused(self):
        self.other()
        name = self.char2.get_display_name(self.char1)
        self.assertEqual(self.type(f"invite {name}"), [NO_TENT_OF_YOURS])
        loose = self.tent()
        self.assertEqual(self.type(f"invite {name}"), [NO_TENT_OF_YOURS])
        loose.delete()
        theirs = self.tent(by=self.char2)
        self.assertEqual(self.type(f"invite {name}"), [NO_TENT_OF_YOURS])
        mine = self.tent(by=self.char1)
        self.assertEqual(self.type("invite"), [WHOM])
        self.assertEqual(self.type("invite me"), [YOURSELF])
        create_object("typeclasses.objects.Object", key="stool", location=self.field)
        self.assertEqual(self.type("invite stool"), [NOBODY])
        create_object("typeclasses.creatures.Creature", key="hen", location=self.field)
        self.assertEqual(self.type("invite hen"), [NOBODY])
        self.char2.location = self.cellar
        self.assertEqual(self.type(f"invite {name}"), [f"Could not find '{name}'."])
        self.assertEqual((mine.guests, theirs.guests), ([], []))


class TestAFireBesideIt(_Camp, _Pitch, EvenniaCommandTest):
    def test_it_burns_beside_one_that_is_pitched_alone(self):
        thing = self.tent()
        fire = self.lit()
        self.assertFalse(fire.is_lit)
        fire.delete()
        thing.delete()
        self.tent(by=self.char1)
        self.assertTrue(self.lit().is_lit)

    def camped(self):
        self.tent(by=self.char1)
        fire = self.lit()
        thermal.apply_thermal_stress(self.char1)
        self.assertTrue(fire.is_lit)                            # receipt
        return fire

    def test_taken_down_in_the_rain_the_fire_goes_out_after(self):
        fire = self.camped()
        self.assertEqual(self.type("take down tent"), [DOWN, RAIN_TAKES_IT, VERY_COLD])
        self.assertFalse(fire.is_lit)

    def test_beside_another_shelter_it_burns_on(self):
        self.lean_to()
        fire = self.camped()
        self.assertEqual(self.type("take down tent"), [DOWN])
        self.assertTrue(fire.is_lit)

    def test_in_fair_weather_it_burns_on(self):
        self.script.set_weather("clear")
        fire = self.camped()
        self.assertEqual(self.type("take down tent"), [DOWN])
        self.assertTrue(fire.is_lit)

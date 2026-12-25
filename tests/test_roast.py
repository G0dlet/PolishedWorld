"""
The roasts (Food Decomposition FO-T11; FOD6, Cooking CP5).

Four recipes in the discipline `cooking`, one portion of raw meat or one fish
each, made by `craft` over a lit fire in the room. The commands are typed through
`execute_cmd` and the wait is fired by hand, as in `tests/test_craft_command.py`;
the clock and the fire's room are `tests/test_fire.py`'s. An age is put on with
`decay.age_by`, a fire burned down with `fire.burn_by`: the expressions the
in-game protocol uses.

- TestEachRoast -- each of the three, on every tier, is one roast that gives
  30 and eats one portion; what each tier says; a wrong meat, dried meat, and
  meat from before the tag are refused.
- TestTheFire -- none, one in the next room, a cold one, embers (FOM46,
  FOM47); one that goes out, burns down or is swept before the act ends leaves
  the meat, and the roll is never made (FOM50).
- TestItsAge -- the share of its life the meat had used is the share the roast
  is born with (FOM48, FOM73: hours for hours), fresh and turning; meat that
  is off is refused at the start and at the end, by its own line (FOM49,
  FOM77).
- TestTheOldestIsTaken -- `craft roast rabbit` with no *from* takes the oldest
  that is not off (FOM74, FOM75), chosen again at the end (FOM76); what lies
  in a sack is not at hand; `from 2-...` is still the player's own choice; a
  recipe that chooses nothing still gets the usage line.
- TestHowItReads -- the names a roast answers to and those it leaves the raw
  meat; the card's fire; the discipline, its title and `recipes cooking`.
- TestTheFish -- the fourth roast (Fishing FI-T9): each of the eight species is
  one roast fish (FIM26), with the fill of the raw one's size (FIM54) and the
  share of its age; the oldest of unlike species is taken; what is said of the
  fire names fish and not meat.
- TestTheLog -- one `craft` line.
"""

from unittest import mock

from evennia.contrib.game_systems.crafting.crafting import (
    _RECIPE_CLASSES,
    _load_recipes,
    craft,
)
from evennia.prototypes.spawner import spawn
from evennia.utils.test_resources import EvenniaCommandTest

from tests.test_activity_log import ActivityLogMixin
from tests.test_craft_command import CraftFixtureMixin
from tests.test_drying_rack import FISH
from tests.test_fire import FireMixin
from tests.test_fish import a_catch
from typeclasses import fire as fires
from typeclasses.consumables import Food
from world import decay, fishing, timed_actions
from world.recipe_mastery import DISCIPLINES

ROASTS = (
    ("roast rabbit", "rabbit_meat", "raw rabbit meat"),
    ("roast wolf", "wolf_meat", "raw wolf meat"),
    ("roast venison", "deer_meat", "raw venison"),
)
# At Craft 20: the critical band is 1-2, 95 fails, 100 fumbles.
FACES = (
    (1, "You turn it at just the right moments. The {} is browned evenly all over."),
    (15, "You turn it over the fire until the {} is done."),
    (90, "The {} is charred on one side, but it is cooked through."),
    (100, "It drops in the ashes and you rake it out. The {} is gritty, but it will fill you."),
)
NO_FIRE = "You need a fire here to roast meat over."
COLD = "The fire here is cold. The meat is as raw as it was."
OFF = "It stinks. No fire will mend it."
START = "You set to work on roast rabbit."


class RoastMixin(FireMixin):
    def setUp(self):
        super().setUp()
        self.char1.skills.get("craft").current = 20

    def meat(self, *ages, proto="rabbit_meat"):
        """One raw portion in char1's pack for each age in hours."""
        pieces = self.give(*[proto] * len(ages))
        for piece, hours in zip(pieces, ages):
            decay.age_by(piece, hours)
        return pieces

    def start(self, command="craft roast rabbit"):
        """Type it; what was said. `self.wait` is the scheduled end or None."""
        with mock.patch("world.timed_actions.delay") as scheduled:
            lines = self.type(command)
        self.wait = scheduled.call_args if scheduled.called else None
        return lines

    def end(self, face=15):
        """Fire the end of the act, the die showing `face`; what was said."""
        self.lines.clear()
        with mock.patch("world.skillcheck.randint", return_value=face) as self.die, \
                mock.patch.object(self.char1, "attempt_skill_improvement", return_value=None):
            CraftFixtureMixin.finish(self, self.wait)
        return list(self.lines)

    def roasts(self):
        return [o for o in self.char1.contents if o.key.startswith("roast ")]

    def assertRefused(self, line, *kept, command="craft roast rabbit"):
        self.assertEqual(self.start(command), [line])
        self.assertIsNone(self.wait)
        self.assertEqual([piece.location for piece in kept], [self.char1] * len(kept))


class TestEachRoast(RoastMixin, EvenniaCommandTest):
    def test_each_on_every_tier(self):
        self.lit()
        for name, proto, _key in ROASTS:
            for face, line in FACES:
                with self.subTest(recipe=name, face=face):
                    (piece,) = self.meat(0, proto=proto)
                    self.assertEqual(self.start(f"craft {name}"), [f"You set to work on {name}."])
                    self.assertEqual(self.end(face)[0], line.format(name))
                    (roast,) = self.roasts()
                    self.assertIsNone(piece.pk)
                    self.assertEqual(roast.key, name)
                    self.assertEqual(roast.restore_amount, 30)
                    self.assertEqual(roast.stage, Food.FRESH)
                    roast.delete()

    def test_a_roast_eaten_gives_thirty_and_twice_the_raw(self):
        self.lit()
        self.meat(0, 0)
        self.start()
        self.end()
        hunger = self.char1.traits.hunger
        hunger.current = 10
        self.type("eat roast")
        self.assertEqual(hunger.current, 40)
        self.type("eat rabbit meat")
        self.assertEqual(hunger.current, 55)

    def test_another_animals_meat_is_not_it(self):
        self.lit()
        (venison,) = self.meat(0, proto="deer_meat")
        missing = "Could not craft roast rabbit without raw rabbit meat."
        self.assertRefused(missing, venison)
        self.assertRefused(missing, venison, command="craft roast rabbit from venison")

    def test_dried_meat_and_meat_with_no_tag(self):
        self.lit()
        (dried,) = self.give("dried_rabbit")
        (old,) = self.meat(0)
        old.tags.remove("raw_rabbit", category="crafting_material")
        self.assertRefused("Could not craft roast rabbit without raw rabbit meat.", dried, old)

    def test_the_three_shut_no_one_out(self):
        _load_recipes()
        for name, _proto, _key in ROASTS:
            with self.subTest(recipe=name):
                cls = _RECIPE_CLASSES[name]
                self.assertEqual(
                    (cls.discipline, cls.min_skill, cls.craft_duration, cls.tool_tag,
                     cls.requires_knowledge),
                    ("cooking", 0, 20, None, False))


class TestTheFire(RoastMixin, EvenniaCommandTest):
    def test_none_and_one_in_the_next_room(self):
        (piece,) = self.meat(0)
        self.assertRefused(NO_FIRE, piece)
        self.lit(room=self.cellar)
        self.assertRefused(NO_FIRE, piece)

    def test_a_cold_one(self):
        (piece,) = self.meat(0)
        fires.burn_by(self.lit(1), 2)
        self.assertRefused(COLD, piece)

    def test_embers_will_do(self):
        self.meat(0)
        self.lit(0.25)
        self.assertEqual(self.start(), [START])
        self.end()
        self.assertEqual(len(self.roasts()), 1)

    def test_the_rain_takes_it_before_the_act_ends(self):
        (piece,) = self.meat(0)
        self.lit()
        self.start()
        self.script.set_weather("raining")
        fires.read_all()
        self.assertEqual(self.end(), [COLD])
        self.die.assert_not_called()
        self.assertEqual(piece.location, self.char1)
        self.assertEqual(self.roasts(), [])
        self.assertIsNone(timed_actions.is_busy(self.char1))

    def test_it_is_gone_before_the_act_ends(self):
        (piece,) = self.meat(0)
        fire = self.lit()
        self.start()
        fire.crumble()
        self.assertEqual(self.end(), [NO_FIRE])
        self.assertEqual(piece.location, self.char1)

    def test_craft_itself_asks_and_not_only_the_command(self):
        (piece,) = self.meat(0)
        self.assertFalse(craft(self.char1, "roast rabbit", piece))
        self.assertEqual(piece.location, self.char1)


class TestItsAge(RoastMixin, EvenniaCommandTest):
    def roasted_at(self, hours):
        self.meat(hours)
        self.start()
        self.end()
        (roast,) = self.roasts()
        return roast

    def test_the_share_used_is_the_share_it_is_born_with(self):
        self.lit()
        for hours, born, stage in (
            (0, 0, Food.FRESH), (12, 36, Food.FRESH),
            (30, 90, Food.TURNING), (47, 141, Food.TURNING),
        ):
            with self.subTest(hours=hours):
                roast = self.roasted_at(hours)
                self.assertAlmostEqual(roast.age_hours, born)
                self.assertEqual(roast.stage, stage)
                roast.delete()

    def test_from_there_it_keeps_three_days(self):
        self.season = "spring"            # one hour to the hour
        self.script.set_weather("clear")
        self.lit()
        roast = self.roasted_at(0)
        self.at_hour(71.9)
        self.assertEqual(roast.stage, Food.FRESH)
        self.at_hour(72)
        self.assertEqual(roast.stage, Food.TURNING)

    def test_meat_that_is_off(self):
        self.lit()
        (piece,) = self.meat(48)
        self.assertRefused(OFF, piece)
        self.assertRefused(OFF, piece, command="craft roast rabbit from raw rabbit meat")

    def test_meat_that_goes_off_before_the_act_ends(self):
        self.lit()
        (piece,) = self.meat(47)
        self.start()
        decay.age_by(piece, 1)
        self.assertEqual(self.end(), [OFF])
        self.assertEqual(piece.location, self.char1)
        self.assertEqual(self.roasts(), [])

    def test_off_is_said_before_the_fire(self):
        (piece,) = self.meat(48)
        self.assertRefused(OFF, piece)


class TestTheOldestIsTaken(RoastMixin, EvenniaCommandTest):
    def test_the_oldest_that_is_not_off(self):
        self.lit()
        fresh, old, off, turning = self.meat(1, 20, 50, 30)
        self.start()
        self.end()
        self.assertIsNone(turning.pk)
        self.assertEqual([p.location for p in (fresh, old, off)], [self.char1] * 3)
        self.start()
        self.end()
        self.assertIsNone(old.pk)

    def test_it_is_chosen_again_at_the_end(self):
        self.lit()
        fresh, old = self.meat(1, 20)
        self.start()
        old.delete()
        self.assertEqual(self.end(), [FACES[1][1].format("roast rabbit")])
        self.assertIsNone(fresh.pk)

    def test_the_last_one_gone_before_the_end(self):
        self.lit()
        (piece,) = self.meat(1)
        self.start()
        piece.delete()
        self.assertEqual(
            self.end(), ["Could not craft roast rabbit without raw rabbit meat."])
        self.assertEqual(self.roasts(), [])

    def test_what_lies_in_a_sack_is_not_at_hand(self):
        self.lit()
        (sack,) = self.give("sack")
        (piece,) = self.meat(0)
        piece.location = sack
        self.assertEqual(
            self.start(), ["Could not craft roast rabbit without raw rabbit meat."])

    def test_the_players_own_choice_is_kept(self):
        self.lit()
        fresh, old = self.meat(1, 20)
        self.assertEqual(self.start("craft roast rabbit from 1-raw rabbit meat"), [START])
        self.end()
        self.assertIsNone(fresh.pk)
        self.assertEqual(old.location, self.char1)

    def test_a_short_name_and_the_fire_named_as_a_tool(self):
        self.lit()
        self.meat(1, 1)
        self.assertEqual(self.start("craft rabbit"), [START])
        self.end()
        self.assertEqual(self.start("craft roast rabbit using fire"), [START])
        self.end()
        self.assertEqual(len(self.roasts()), 2)

    def test_a_recipe_that_chooses_nothing_gets_the_usage_line(self):
        for command in ("craft twine", "craft roast", "craft"):
            with self.subTest(command=command):
                (line,) = self.start(command)
                self.assertTrue(line.startswith("Usage: craft <recipe>"))
                self.assertIsNone(self.wait)


class TestHowItReads(RoastMixin, EvenniaCommandTest):
    def test_the_names_it_answers_to(self):
        raw = {name for _r, proto, _k in ROASTS for name in ("meat", "venison")}
        for name, _proto, _key in ROASTS:
            with self.subTest(roast=name):
                (roast,) = self.give(name.replace(" ", "_"))
                self.assertIn("roast", roast.aliases.all())
                self.assertFalse(raw & set(roast.aliases.all()))
                roast.delete()

    def test_the_raw_meat_keeps_its_own(self):
        (venison,) = self.meat(0, proto="deer_meat")
        self.give("roast_venison")
        self.assertEqual(self.char1.search("venison", quiet=True), [venison])

    def test_its_three_lines(self):
        (roast,) = self.give("roast_wolf")
        said = []
        for hours in (0, 72, 72):
            decay.age_by(roast, hours)
            said.append(self.type("look roast")[-1])
        self.assertEqual(said, [
            "It smells of smoke and fat.",
            "The fat has gone dull, and it smells stale.",
            "It has gone off and stinks.",
        ])

    def test_the_card_names_the_fire(self):
        text = "\n".join(self.type("recipes roast venison"))
        self.assertRegex(text, r"Needs: +1x raw_venison, and a lit fire in the room")
        text = "\n".join(self.type("recipes twine"))
        self.assertRegex(text, r"Needs: +3x fiber\n")

    def test_the_discipline_and_its_title(self):
        self.assertIn(("cooking", "Cook"), DISCIPLINES)
        self.char1.recipe_mastery.add("roast rabbit", 5)
        text = "\n".join(self.type("recipes cooking"))
        self.assertIn("Apprentice Cook", text)
        for name, _proto, _key in ROASTS:
            self.assertIn(name, text.lower())


class TestTheFish(RoastMixin, EvenniaCommandTest):
    COMMAND = "craft roast fish"

    def land(self, damage="whole", hours=0, **catch):
        fish, _ = fishing.land(self.char1, a_catch(**catch), damage)
        decay.age_by(fish, hours)
        return fish

    def roast(self, command=COMMAND):
        self.assertEqual(self.start(command), ["You set to work on roast fish."])
        self.end()
        (roast,) = self.roasts()
        roast.location = self.char1.location      # out of the next one's way
        return roast

    def test_every_species_is_roast_fish(self):
        self.lit()
        got = {}
        for proto in FISH:
            fish = self.land(species=proto)
            roast = self.roast()
            got[proto] = (roast.key, roast.shelf_life, roast.db.recipe, fish.pk)
        self.assertEqual(got, dict.fromkeys(FISH, ("roast fish", 72, "roast fish", None)))

    def test_every_tier_gives_the_same_and_says_so(self):
        self.lit()
        for face, line in FACES:
            self.land(siz=5)
            self.start(self.COMMAND)
            self.assertEqual(self.end(face)[0], line.format("roast fish"))
            (roast,) = self.roasts()
            self.assertEqual(roast.restore_amount, 60)
            roast.delete()

    def test_the_fill_follows_the_raw_ones_size(self):
        self.lit()
        got = {}
        for siz in (1, 2, 3, 4, 5, 8):
            self.land(siz=siz)
            got[siz] = self.roast().restore_amount
        self.assertEqual(got, {1: 20, 2: 20, 3: 40, 4: 40, 5: 60, 8: 60})

    def test_one_that_was_never_landed_feeds_as_a_middling_one(self):
        self.lit()
        self.meat(0, proto="cod")
        self.assertEqual(self.roast().restore_amount, 40)

    def test_the_share_the_harm_used_is_the_share_it_is_born_with(self):
        self.lit()
        self.land("torn")
        self.assertAlmostEqual(self.roast().age_hours, 36)
        self.land("torn", hours=18)
        roast = self.roast()
        self.assertAlmostEqual(roast.age_hours, 90)
        self.assertEqual(roast.stage, Food.TURNING)

    def test_its_look_says_the_size_and_not_the_harm(self):
        self.lit()
        self.land("bruised", siz=1)
        roast = self.roast()
        self.assertEqual(
            roast.return_appearance(self.char1).split(roast.db.desc)[1].split("\n"),
            ["", "There is little on it, a few mouthfuls.", "It smells of smoke and fat."])

    def test_the_oldest_of_unlike_species_and_sizes(self):
        self.lit()
        young = self.land(species="conger", siz=6, hours=1)
        old = self.land(species="mackerel", siz=1, hours=20)
        self.roast()
        self.assertIsNone(old.pk)
        self.assertEqual(young.location, self.char1)

    def test_the_players_own_choice_is_kept(self):
        self.lit()
        cod = self.land(species="cod", hours=1)
        old = self.land(species="mackerel", hours=20)
        self.roast("craft roast fish from cod")
        self.assertIsNone(cod.pk)
        self.assertEqual(old.location, self.char1)

    def test_what_is_said_of_the_fire_names_fish(self):
        fish = self.land()
        self.assertRefused(
            "You need a fire here to roast fish over.", fish, command=self.COMMAND)
        fires.burn_by(self.lit(1), 2)
        self.assertRefused(
            "The fire here is cold. The fish is as raw as it was.", fish, command=self.COMMAND)
        decay.age_by(fish, 48)
        self.assertRefused(OFF, fish, command=self.COMMAND)

    def test_meat_and_dried_fish_are_not_it(self):
        self.lit()
        (venison, dried) = self.give("deer_meat", "dried_fish")
        self.assertRefused(
            "Could not craft roast fish without raw fish.", venison, dried,
            command=self.COMMAND)

    def test_the_names_it_answers_to(self):
        (roast, dried) = self.give("roast_fish", "dried_fish")
        self.assertEqual(roast.aliases.all(), ["roast"])
        self.assertEqual(dried.aliases.all(), [])
        raw = self.land()
        self.assertEqual(self.char1.search("fish", quiet=True), [raw])
        self.assertEqual(self.char1.search("roast", quiet=True), [roast])
        self.assertEqual(self.char1.search("dried", quiet=True), [dried])

    def test_it_shuts_no_one_out(self):
        _load_recipes()
        cls = _RECIPE_CLASSES["roast fish"]
        self.assertEqual(
            (cls.discipline, cls.min_skill, cls.craft_duration, cls.tool_tag,
             cls.requires_knowledge),
            ("cooking", 0, 20, None, False))


class TestTheLog(ActivityLogMixin, RoastMixin, EvenniaCommandTest):
    def test_one_craft_line(self):
        self.lit()
        self.meat(0)
        self.start()
        self.end()
        (line,) = self.activity_records("craft")
        self.assertEqual(
            (line["recipe"], line["consumed"], line["product"], line["tier"], line["duration"]),
            ("roast rabbit", ["raw rabbit meat"], ["roast rabbit"], "success", 20))

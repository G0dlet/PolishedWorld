"""
Seven locations, as data: `wounds.locations_of` answers what each of a body's
seven locations is, for a panel, and `wounds.report` is built on it.
Character Panel, Task CL-T2 (docs/PolishedWorld_Character_Panel_Decomposition.md;
CLD3).

The fixture is `tests.test_wound_report`'s: char1 at CON 10, SIZ 11 -- head 5,
chest 7, abdomen 6, arms 4, legs 5 -- with `world.wounds._now` and
`world.wounds.delay` patched and Glancing Blow off.

WHAT EACH TEST PUTS PRESSURE ON
-------------------------------
- An unhurt body has seven entries, each *intact*, in `body.LOCATIONS`'
  order (CLM5: a location left out when intact). The order is the body's
  when the stored damage keeps another (CLM6).
- Each level at its boundary reads the more severe: 0 Hit Points is a
  Serious Wound, minus the maximum a Major one (CLM7: the milder level).
- `hp` is the book's figure, below 0 if so, as `status` has it (CLM11:
  floored at 0).
- A lost test on a limb reads *useless*, the word `status` prints, and not
  the stored key *disabled* (CLM8); a won Major Wound reads *maimed*.
- A running clock is `bleeding`; a stopped one is not, though the wound is
  still Major (CLM9). No minutes are sent.
- A First Aid mark is `tended`, read from the marks and not the states
  (CLM10).
- A starving body's seven Minor Wounds are here, though `report` has no
  line for them.
- An object with no body has no entry.
- Every line `report` gives has its entry here, with the same figures and
  the same words, and every location with something to say has its line.

HOW TO RUN
----------
    evennia test --settings settings.py tests.test_wound_locations
"""

from world import wounds
from world.body import LOCATIONS

from tests.test_wound_report import _Report
from tests.test_wound_states import LOSE

MAXIMA = {
    "head": 5, "chest": 7, "abdomen": 6,
    "right_arm": 4, "left_arm": 4, "right_leg": 5, "left_leg": 5,
}


def entry(key, hp, level, state=None, bleeding=False, tended=False):
    return {
        "key": key, "name": key.replace("_", " "), "hp": hp, "max": MAXIMA[key],
        "level": level, "state": state, "bleeding": bleeding, "tended": tended,
    }


class TestLocations(_Report):
    def entries(self):
        return wounds.locations_of(self.char1)

    def entry_for(self, key):
        return next(e for e in self.entries() if e["key"] == key)

    def test_an_unhurt_body_has_seven_intact_entries_in_order(self):
        self.assertEqual(self.entries(), [
            entry("head", 5, wounds.INTACT),
            entry("chest", 7, wounds.INTACT),
            entry("abdomen", 6, wounds.INTACT),
            entry("right_arm", 4, wounds.INTACT),
            entry("left_arm", 4, wounds.INTACT),
            entry("right_leg", 5, wounds.INTACT),
            entry("left_leg", 5, wounds.INTACT),
        ])

    def test_the_entries_keep_the_bodys_order_not_the_stored_damages(self):
        self.blow(5, "left_leg", made=None)     # stored first
        self.blow(5, "head", made=None)
        self.assertEqual(list(self.char1.db.body_damage), ["left_leg", "head"])
        self.assertEqual([e["key"] for e in self.entries()], list(LOCATIONS))

    def test_each_level_at_its_boundary_is_the_more_severe(self):
        self.char1.db.body_damage = {
            "head": 1,          # 4/5: Minor
            "chest": 7,         # 0/7: Serious, the boundary
            "abdomen": 12,      # -6/6: Major, the boundary
            "right_arm": 3,     # 1/4: Minor, one above
            "left_arm": 4,      # 0/4: Serious
            "right_leg": 9,     # -4/5: Serious, one above Major
            "left_leg": 10,     # -5/5: Major
        }
        self.assertEqual([(e["key"], e["hp"], e["level"]) for e in self.entries()], [
            ("head", 4, wounds.MINOR),
            ("chest", 0, wounds.SERIOUS),
            ("abdomen", -6, wounds.MAJOR),
            ("right_arm", 1, wounds.MINOR),
            ("left_arm", 0, wounds.SERIOUS),
            ("right_leg", -4, wounds.SERIOUS),
            ("left_leg", -5, wounds.MAJOR),
        ])

    def test_hp_is_the_books_figure_below_0(self):
        self.char1.db.body_damage = {"left_arm": 6}
        self.assertEqual(self.entry_for("left_arm"), entry("left_arm", -2, wounds.SERIOUS))

    def test_a_lost_test_reads_useless_and_a_won_major_wound_maimed(self):
        self.blow(5, "left_arm", roll=LOSE)     # arm 4: -1, Serious, lost
        self.blow(10, "left_leg")               # leg 5: -5, Major, won
        self.assertEqual(self.entry_for("left_arm"),
                         entry("left_arm", -1, wounds.SERIOUS, state="useless"))
        self.assertEqual(self.entry_for("left_leg"),
                         entry("left_leg", -5, wounds.MAJOR, state="maimed", bleeding=True))

    def test_a_running_clock_bleeds_and_a_stopped_one_does_not(self):
        self.blow(8, "left_arm")                # arm 4: -4, Major, won
        self.assertEqual(self.entry_for("left_arm"),
                         entry("left_arm", -4, wounds.MAJOR, state="maimed", bleeding=True))
        wounds.stop_clock(self.char1, "left_arm")
        self.assertEqual(self.entry_for("left_arm"),
                         entry("left_arm", -4, wounds.MAJOR, state="maimed"))

    def test_a_mark_reads_tended(self):
        self.char1.db.body_damage = {"left_arm": 1}
        self.assertFalse(self.entry_for("left_arm")["tended"])
        wounds.mark_tended(self.char1, "left_arm")
        self.assertEqual(self.entry_for("left_arm"),
                         entry("left_arm", 3, wounds.MINOR, tended=True))
        self.assertEqual([e["key"] for e in self.entries() if e["tended"]], ["left_arm"])

    def test_a_starving_body_has_seven_minor_wounds_report_leaves_out(self):
        self.starve(1)
        self.assertEqual([(e["key"], e["hp"], e["level"]) for e in self.entries()],
                         [(key, MAXIMA[key] - 1, wounds.MINOR) for key in LOCATIONS])
        self.assertEqual(self.report(), [])

    def test_an_object_with_no_body_has_no_entry(self):
        self.assertEqual(wounds.locations_of(self.obj1), [])

    def test_every_line_report_gives_has_its_entry_with_the_same_words(self):
        self.blow(5, "left_arm", roll=LOSE)     # useless
        self.blow(8, "right_arm")               # maimed, bleeding
        damage = dict(self.char1.db.body_damage)
        damage["chest"] = 1
        self.char1.db.body_damage = damage
        wounds.mark_tended(self.char1, "chest")  # a Minor Wound, tended
        lines = self.report()
        said = []
        for e in self.entries():
            words = [wounds.LEVEL_WORDS.get(e["level"]), e["state"],
                     wounds.BLEEDING if e["bleeding"] else None,
                     wounds.TENDED if e["tended"] else None]
            words = [word for word in words if word]
            line = next((line for line in lines
                         if line.startswith(f"{e['name']:<11}")), None)
            if not words:
                self.assertIsNone(line, e["key"])
                continue
            said.append(e["key"])
            self.assertIsNotNone(line, e["key"])
            self.assertIn(f"{e['hp']:>3}/{e['max']:<3}", line)
            rest = line[line.index("/") + 4:]
            self.assertEqual([part.split(" (")[0] for part in rest.split(", ")], words)
        self.assertEqual(said, ["chest", "right_arm", "left_arm"])
        self.assertEqual(len(lines), len(said))

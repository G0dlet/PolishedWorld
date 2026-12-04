"""
A creature's Evade and Combat Actions (Close Combat Decomposition ML-T8;
Combat Design ML2).

`Creature.evade` and `Creature.combat_actions` are fields, None on the
class and not autocreated, as `con` is (CE3, CE13): a creature without
them does not defend, and a read must not write a row. The rabbit has
the hawk's row, Evade 90 % and 4 Combat Actions (Monsters of Legend
p. 113); its `flee_skill` stays the hunt's 30 (CE10).

- **TestTheFields** -- a bare creature answers None and holds no row
  after the read; a spawned rabbit holds 90 and 4, with 30 beside them.

No census: unlike CON, a creature prototype may leave both out.
"""

from evennia.prototypes.spawner import spawn
from evennia.utils.create import create_object
from evennia.utils.test_resources import EvenniaTest

from typeclasses.creatures import Creature


class TestTheFields(EvenniaTest):
    """The two fields on the class, and the rabbit's two rows (ML2)."""

    def test_the_class_answers_none_and_a_read_writes_no_row(self):
        # MLM24: with Evennia's default autocreate=True the read writes a
        # row holding None. Both fields are read, then both rows asked.
        beast = create_object(Creature, key="testbeast")
        self.assertEqual(
            (beast.evade, beast.combat_actions,
             bool(beast.attributes.has("evade")),
             bool(beast.attributes.has("combat_actions"))),
            (None, None, False, False),
        )

    def test_the_rabbit_has_the_hawks_row(self):
        # MLM25: Evade written as the hunt's 30. The stored rows are read,
        # not the fields, so the prototype answers and not the class.
        rabbit = spawn("rabbit")[0]
        self.assertEqual(
            (rabbit.attributes.get("evade"),
             rabbit.attributes.get("combat_actions"),
             rabbit.flee_skill),
            (90, 4, 30),
        )

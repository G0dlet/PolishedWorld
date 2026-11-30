"""
world/melee.py
==============
Close combat (Combat Design §4.16, ML1-ML21; the Close Combat
Decomposition, slice ML). Born at ML-T9 with no code: the questions the
fight asks a body are answered by the body itself.

WHAT A BODY ANSWERS (MLD8)
--------------------------
`Character` and `Creature` carry the same readers by the same names, as
CE9 gave them `apply_health_damage`:

    armour_at(location)   -> int, the Armour Points at one Hit Location
    evade_value()         -> Evade %, or None for a body that does not defend
    combat_actions_max()  -> the body's own pool, without a shield's one
    is_helpless()         -> collapsed or senseless, read without waking
    physical_modifier()   -> the roll's physical penalty; 0 for a creature
    note_fought()         -> the stamp (ML13); nothing on a creature
    attempt_skill_improvement(skill_key, outcome, meaningful=True)
                          -> the improvement's gate; None on a creature

This module never asks for the class. A census,
tests/test_melee_census.py, holds it and commands/melee_commands.py free
of `isinstance`, `inherits_from` and `is_typeclass`: the fourth guard
beside ML6's three, which ML-T13 writes there.

NOT HERE YET
------------
    fighting_with   what is fought with (ML-T10, MLD6)
    the pool        Combat Actions as a count and a stamp (ML-T11)
    modifiers       the blow's situational rows (ML-T12)
    exchange        one blow between two bodies (ML-T13)

Each task takes its line out when it lands.
"""

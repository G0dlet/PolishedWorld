"""
The `help shelter` topic (Shelter RO-T7).

It says what no single command's help can: who gets a place, when, and why one
who stands beside a shelter is wet. The places are read from the classes in
`typeclasses/shelter.py`, and are the only number in it. What a shelter costs
and how long it takes is told by the commands.

A module of its own, as `help warmth`'s is, and for the same reason:
`world/help_entries.py` is imported while Evennia builds `default_cmds`.
`typeclasses.shelter` reaches nothing that defines a command at import.
"""

from evennia.utils.utils import int2str

from typeclasses.shelter import LeanTo, Tent


def help_text():
    """The full `help shelter` text, built from the classes at the call."""
    return (
        "A shelter keeps rain and snow off those who have a place in it. Stand "
        "where it stands, and you take a free place by yourself once the rain "
        "or the snow reaches you: first come, first served. You keep it until "
        "you leave. |wLook|n at a shelter to see who has a place and what room "
        "is left. If you find none, you are told why.\n\n"
        f"|wA lean-to|n keeps rain and snow off {int2str(LeanTo.PLACES)}, whoever "
        "they are. Anyone can build one out of sticks and plant fibre, and "
        "anyone can put new ones in it when it sags.\n\n"
        f"|wA tent|n keeps them off {int2str(Tent.PLACES)}. One place is always "
        "kept for whoever pitched it, and the others are for those they "
        "|winvite|n. It must be made first, and can be carried from camp to "
        "camp.\n\n"
        "|wThe weather|n wears both. A lean-to falls in the end, unless it is "
        "mended. A tent that is worn through keeps nothing off until it is taken "
        "down and |wrepair|ned.\n\n"
        "|wA fire|n beside either can be lit in rain and snow and burns through "
        "them. It takes nobody's place. Neither warms you. The fire does that.\n\n"
        "See |whelp build lean-to|n, |whelp pitch tent|n, |whelp invite|n, "
        "|whelp build fire|n and |whelp warmth|n."
    )


def help_entry():
    """The file-help dict for `world/help_entries.py`."""
    return {
        "key": "shelter",
        "aliases": ["tent", "lean-to", "camp"],
        "category": "Survival",
        "text": help_text(),
    }

"""
The `help warmth` topic (Cold and Heat TH-T3).

It says what no single command's help can carry: what makes a body cold or
hot, what that costs, and the answers there are. The words and the costs are
read from `world.thermal`, so the topic and `status` cannot part. No figure is
in it (Temperature Design KQ6).

A module of its own, as `help shooting`'s is and for the same reason:
`world/help_entries.py` is imported while Evennia builds `default_cmds`, so
nothing reached from there may import a contrib that defines a command at
import. `world.thermal` imports only `world.wet` and `world.weather`, and
none of them reaches further until it is called.

The topic is built once, when `world/help_entries.py` is imported, and so
follows a change at a reload.
"""

from world import thermal


def help_text():
    """The full `help warmth` text, built from `thermal`'s tables at the call."""
    cold, heat = (", ".join(thermal.WORDS[side]) for side in ("cold", "heat"))
    return (
        "What you wear, the season and the weather decide how warm you are. "
        "|wstatus|n says it in a word, and you are told when it gets worse "
        "and when it lets go.\n\n"
        f"|wCold|n: {cold}. It comes with winter and with snow, and "
        f"{thermal.COSTS['cold']}. With nothing on you are "
        f"{thermal.WORDS['cold'][0]} even on a mild day, and a single sound "
        "garment answers that.\n\n"
        f"|wHeat|n: {heat}. It comes with summer, and with too many layers "
        f"in any season, and {thermal.COSTS['heat']}.\n\n"
        "|wWhat helps|n: |wwear|n more, or |wremove|n some. Everything you "
        "wear counts, armour too, and so does what is hidden under something "
        "else. A worn garment warms less until you |wrepair|n it. A roof "
        "keeps out both the winter and the summer. A fire takes the cold off "
        "everyone near it for as long as it burns, embers too, and never "
        "makes you too warm.\n\n"
        "See |whelp wear|n, |whelp remove|n, |whelp repair|n and "
        "|whelp build fire|n."
    )


def help_entry():
    """The file-help dict for `world/help_entries.py`."""
    return {
        "key": "warmth",
        "aliases": ["cold", "heat"],
        "category": "Survival",
        "text": help_text(),
    }

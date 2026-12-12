"""
The `help shooting` topic (Projectiles PJD14 (2); PJ-T25).

It says what no single command's help can carry: that a fight has a
distance, where one begins and that an animal with a temper closes; what a
sling takes and that a bow has no arrow yet; what *guarded* does to one who
shoots; the den, where everything stands close (PJD5); and that `hunt`
knows nothing of a sling (PJ11). No figure is in it (PJD14's *Rejected*).

WHERE IT STANDS, AND WHAT IT IMPORTS (PJ-T25's STOPP 0, val 1)
--------------------------------------------------------------
`world/help_entries.py` is imported while Evennia builds `default_cmds`
(`evennia._init` -> `cmdset_account` -> `help.py` -> `filehelp`). A module
reached from there that defines a command on `default_cmds` at import -- the
dice contrib through `world/melee.py`, the clothing contrib once through
`world/gear.py` -- finds it `None`, and the server does not start. So the
topic is a module of its own, as `help death`'s is, reading `world.distance`
(which imports nothing of the game's) and `world.gear` (whose one contrib
import is made inside the two functions that use it), and nothing else.
The tactics' names are written here, as `tactics`' own help writes them,
and a test holds them to `melee.GUARDED` and `melee.AGGRESSIVE`.

Every constant is read at the call, through its module, so a test that
changes one reads the change; the topic itself is built once, when
`world/help_entries.py` is imported, and so follows a change at a reload.
"""

from world import distance, gear

# The launchers the topic speaks of, by their rows in `gear.WEAPONS`.
_SLING = "sling"
_BOW = "bow"


def _word(launcher):
    """The player's word for what a launcher takes (`gear.AMMUNITION_KINDS`)."""
    return gear.AMMUNITION_KINDS[gear.WEAPONS[launcher]["ammunition"]]


def _bow_sentence():
    """The bow's want of arrows while no row is of its kind (PJD8 (3)),
    and nothing once one is."""
    kind = gear.WEAPONS[_BOW]["ammunition"]
    if gear.any_of_kind(kind):
        return ""
    return (f" A bow takes {gear.AMMUNITION_KINDS[kind]}, and none are made "
            "yet: it has nothing to loose.")


def help_text():
    """The full `help shooting` text, built from the constants at the call."""
    close, open_ = distance.CLOSE, distance.OPEN
    steps = " or ".join(f"|w{step}|n" for step in distance.STEPS)
    return (
        "A sling reaches across the space between you and what you fight, "
        "and that space is part of every fight.\n\n"
        f"|wDistance|n: two bodies in a fight stand {steps}. A fight "
        f"begins |w{open_}|n unless the place says otherwise: where there is "
        "no room to stand apart, as in a den under the stone, everything "
        f"stands |w{close}|n. Standing {close}, a blow lands; standing "
        f"{open_}, only a shot does, and whoever strikes must first take a "
        "step nearer. An animal with a temper does not wait to be shot: it "
        f"comes for you, and once it stands {close} you are fighting it at "
        "arm's length.\n\n"
        f"|wThe sling|n takes {_word(_SLING)} of clay, which break where "
        "they strike. Each shot takes one from what you carry yourself, "
        f"never from a sack or a pack.{_bow_sentence()}\n\n"
        "|wTactics|n: |wguarded|n keeps a Combat Action back to defend "
        "with, so one who has few may not shoot once the animal is on them. "
        "|waggressive|n shoots whenever it can, and keeps nothing back.\n\n"
        "|wHunting|n: |whunt|n knows nothing of a sling, and for a rabbit "
        "it is the surer way.\n\n"
        "See |whelp shoot|n, |whelp load|n, |whelp aim|n and "
        "|whelp tactics|n."
    )


def help_entry():
    """The file-help dict for `world/help_entries.py`."""
    return {
        "key": "shooting",
        "aliases": ["distance"],
        "category": "Combat",
        "text": help_text(),
    }

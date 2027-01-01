"""
File-based help entries. These complements command-based help and help entries
added in the database using the `sethelp` command in-game.

Control where Evennia reads these entries with `settings.FILE_HELP_ENTRY_MODULES`,
which is a list of python-paths to modules to read.

A module like this should hold a global `HELP_ENTRY_DICTS` list, containing
dicts that each represent a help entry. If no `HELP_ENTRY_DICTS` variable is
given, all top-level variables that are dicts in the module are read as help
entries.

Each dict is on the form
::

    {'key': <str>,
     'text': <str>}``     # the actual help text. Can contain # subtopic sections
     'category': <str>,   # optional, otherwise settings.DEFAULT_HELP_CATEGORY
     'aliases': <list>,   # optional
     'locks': <str>       # optional, 'view' controls seeing in help index, 'read'
                          #           if the entry can be read. If 'view' is unset,
                          #           'read' is used for the index. If unset, everyone
                          #           can read/view the entry.

"""

# Built from live constants, so each topic says what its system does: `help
# death` and the line a dying character receives (world/death_contract.py),
# `help chargen` and the creation menu (world/chargen.py), `help alpha` and the
# connection screen's line (world/alpha_contract.py), `help shooting`
# (world/shooting_help.py), `help warmth` (world/warmth_help.py), `help
# shelter` (world/shelter_help.py), and `help fatigue`, which is `help sleep`'s
# text too (world/sleep_help.py). If an import ever fails with ImportError, Evennia
# logs "Could not find file-help module" and skips EVERY entry in this module
# -- `help death` answering in-game is the receipt that it loaded. Any other
# error stops the server from starting: this module is imported while Evennia
# builds `default_cmds`, so nothing reached from here may import a contrib
# that defines a command or a cmdset at import (`world/fight.py` does,
# through the dice contrib; Projectiles PJ-T25's STOPP 0).
from world.death_contract import help_entry as _death_help_entry
from world.chargen import help_entry as _chargen_help_entry
from world.alpha_contract import help_entry as _alpha_help_entry
from world.shooting_help import help_entry as _shooting_help_entry
from world.sleep_help import help_entry as _sleep_help_entry
from world.shelter_help import help_entry as _shelter_help_entry
from world.warmth_help import help_entry as _warmth_help_entry

HELP_ENTRY_DICTS = [
    {
        "key": "evennia",
        "aliases": ["ev"],
        "category": "General",
        "locks": "read:perm(Developer)",
        "text": """
            Evennia is a MU-game server and framework written in Python. You can read more
            on https://www.evennia.com.

            # subtopics

            ## Installation

            You'll find installation instructions on https://www.evennia.com.

            ## Community

            There are many ways to get help and communicate with other devs!

            ### Discussions

            The Discussions forum is found at https://github.com/evennia/evennia/discussions.

            ### Discord

            There is also a discord channel for chatting - connect using the
            following link: https://discord.gg/AJJpcRUhtF

        """,
    },
    _death_help_entry(),
    _chargen_help_entry(),
    _alpha_help_entry(),
    _shooting_help_entry(),
    _warmth_help_entry(),
    _shelter_help_entry(),
    _sleep_help_entry(),
]

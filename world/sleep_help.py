"""
The text of `help sleep` and the topic `help fatigue` (Sleep and Bedroll NI-T9,
NID1-NID5).

It says what no single command's help can: why a body is tired, what takes it
away, what a bed is, and what the time logged out does. The words are the
levels' own (`world.fatigue.LEVELS`), and the only figures are real time,
worked out from the constants of `world/sleep.py` and the game's clock at the
call, so none is typed here.

Two names for one text: Evennia lets a command's help go before a topic of the
same name (`CmdHelp.func`, `all_topics`), so `help sleep` is `CmdSleep.get_help`
and the topic is called *fatigue*, with the words a tired player would try.

A module of its own, as `help warmth`'s is, and for the same reason:
`world/help_entries.py` is imported while Evennia builds `default_cmds`.
`world.sleep` reaches nothing that defines a command at import.

The topic is built once, when `world/help_entries.py` is imported, and follows
a change at a reload; `help sleep` is built each time it is asked for.
"""

from django.conf import settings

from world import fatigue, sleep

MINUTE = 60
HOUR = 3600


def _about(seconds, unit, word):
    """*about 10 real minutes*, to the nearest whole one."""
    count = round(seconds / unit)
    return f"about {count} real {word}{'' if count == 1 else 's'}"


def help_text():
    """The full text, built from the constants at the call."""
    steps = ", ".join(level.word for level in reversed(fatigue.LEVELS))
    bedded, ground, rest = (fatigue.word_for(row.ceiling)
                            for row in (sleep.BEDDED, sleep.GROUND, sleep.REST))
    night = _about(sleep.real_seconds(sleep.NIGHT_HOURS), MINUTE, "minute")
    away = _about(sleep.NIGHT_HOURS * HOUR / settings.TIME_FACTOR, HOUR, "hour")
    step = _about(sleep.real_seconds(sleep.REST.hours), MINUTE, "minute")
    return (
        "A long day awake wears you down a step at a time, and cold, heat and "
        f"too heavy a load do it sooner: {steps}. |wstatus|n says where you "
        "stand. Each step makes all you do with your body harder, and at the "
        "last you fall where you are.\n\n"
        "|wSleep|n mends it. You wake by yourself when there is no more to "
        f"gain. A whole night takes {night} and starts the day again. |wwake|n "
        "gets you up before that, and what you have slept is not lost.\n\n"
        f"|wBedding|n is what it takes to wake {bedded}: a bedroll you carry, "
        "or the pallets in the temple. On the bare ground sleep is slower, and "
        f"brings you no further than {ground}. A roof or a tent keeps you dry, "
        "but is no bedding.\n\n"
        "|wA bedroll|n can be made by anyone, and wears as it is slept on. Worn "
        "through, it gives no rest until you |wrepair|n it. You can sleep on "
        "one that is packed away in a sack, but take it out to mend it.\n\n"
        f"|wRest|n is to sit down for a while. It gives back a step in {step}, "
        f"and no further than {rest}. It does not shorten the day.\n\n"
        "|wWhen you log out|n you sleep where you stand, on the bedding you "
        f"have there. A night is then {away}. After a night on the bare ground "
        f"you wake {ground} at best, even if you lay down {bedded}. Less than a "
        "night can only do you good.\n\n"
        "|wAsleep|n you can look and speak, but not use your hands or feet. "
        "Typing a direction does not wake you; |wwake|n does. You cannot "
        "defend yourself. A beast's warning wakes you, and so does a blow, or "
        "a friend with |wwake <someone>|n. The cold and the rain do not.\n\n"
        "|wIf you fall|n from weariness, you sleep where you fell. Nothing "
        "wakes you at first. Soon you are told that you can |wwake|n.\n\n"
        "See |whelp rest|n, |whelp wake|n, |whelp repair|n and "
        "|whelp shelter|n."
    )


def help_entry():
    """The file-help dict for `world/help_entries.py`."""
    return {
        "key": "fatigue",
        "aliases": ["tired", "weariness", "bedroll", "bedding"],
        "category": "Survival",
        "text": help_text(),
    }

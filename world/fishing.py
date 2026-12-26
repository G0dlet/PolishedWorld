"""
Fishing: which fish is there, how willing it is, how large, the fish itself
(Fishing Decomposition FID7, FID11; FI-T7 to FI-T9), the wait for it, the
strike and the play (FID9; FI-T14 to FI-T16). The table is
`world/fish_data.py`.

This module is the one that makes a catch: `measure` its numbers, and `land`
the item. The draw and the numbers read nothing of
the world: the season, the time and the weather are handed in, so each
function can be tested without a running game. The wait is what reads them,
in `_fish_comes`.

HOW A FISH IS CHOSEN
--------------------
1. `eligible`: two gates, the water with its season and the angler's skill
   against the species' floor.
2. `draw`: one of those, by abundance.
3. `bite_modifier`: what the time, the weather and the bait add to one
   `skill_check` on Fishing. The right hour or weather is worth +20, the
   core book's *Simple* (page 40 of the PDF, *Difficulty and Haste
   Modifiers*); the wrong one is *Routine*, 0, and never a penalty. At -20 a
   new angler on a clear autumn day would land one bite in twelve, which is
   the gate FID7 chose not to have.

SIZ
---
The core book makes a point of SIZ *roughly* 3.5 kilograms, a straight line
(Brawn, page 48 of the PDF). This ladder departs from it: the weight doubles
at each step. On the book's line most fish of the shore are SIZ 1, and a
tackle that holds one SIZ and not the next (FP2) has nearly nothing to read.
The ladder stands on the project's own rabbit (SIZ 4, about 2 kg), and at
SIZ 8, a roe deer, 16 to 32 kg meets the book's 28. It is for fish; a
person's SIZ is the book's. Arms of Legend's kit, for fish of *SIZ 2 or
less*, then holds half a kilo where the book's line gives it seven, which
the kit's own task has to weigh.

WHAT A FISH IS WORTH
--------------------
Its fill is one of three, by SIZ (`FILL`; FID11, FI-T8's STOPP 0): a small
one feeds as a handful of berries, a middling one a little more than a
portion of raw meat (15), and a large one, above SIZ 4, as the two portions
of a rabbit.

Dried or roast it keeps its size and is worth more (`MADE_FILL`; FI-T9's
STOPP 0), by the steps meat takes, 15 raw, 20 dried and 30 roast, rounded to
fives: a large one is still a rabbit's two portions.

Its harm is time (Fishing Design FD3). `HARM` is the share of the fresh span
used up at the catch, and does nothing else: a torn fish feeds as a whole one
does while it is fresh.

THE WAIT
--------
`cast` takes the angler's timed-action slot, and `_beat` runs in it as a
rest's tick does. A beat is `BEAT` real seconds, and a cast has at most
`BEATS`. Each says one line to the angler alone: a quiet one, or a sign.

From the second beat on a fish comes on one in three (`SIGN_CHANCE`). It is
drawn and tested once, there and then: a made test is a TAKE, a failed one a
NIBBLE. After a nibble the wait goes on and another fish may come, so sitting
still is worth it. A sign stands until the next beat, so one beat is also the
window an angler has to `strike` (FQ2), with no clock of its own. A take left
alone goes off, and that cast is over.

Below `CLEAR_AT` the two signs read as one line, word for word (Fishing
Design G2): nothing in the text can tell them apart, for a script either.

The cast is kept in `angler.ndb.fishing` with the slot's marker, as a
healer's note is (`wounds.note_treatment`), and is believed only while that
marker is the live action. A reload empties both; a cast cut short leaves a
note no one reads, which the next cast writes over. `sign_of` is the reader.

A cast costs a worm, whatever comes of it (Adam, 2026-12-26): it goes on the
hook when the line goes out, and is spent there and nowhere else. The note
keeps its kind, `bait`, which is what the fish are tested against. The rest of
the cast is free: a nibble let be costs nothing more. The wait takes no fish.
Two anglers may each feel the last one; it is the first `strike`'s.

A ground and a whole line are asked for again at each beat (`refusal`), so
neither is held: a line put down or given away during the wait ends it.

THE STRIKE
----------
`strike` rolls nothing: the bite was tested when the fish came. On a sign it
ends the wait, whatever was there. On a take it draws the fish's numbers and
then claims one from the ground, there and not at the landing, so two anglers
cannot play the last one (Fishing Design section 11); who finds none left has
learnt nothing. A fish that gets away is not given back (FQ8).

A hooked fish has a slot and a marker of its own, so the beat that was still
to come belongs to no one. What was hooked lies in the same note, as `measure`
gave it, for the play to read. On a quiet beat a strike does nothing: who
strikes blindly draws in a bare hook at the first nibble.

The line that is out is settled here: the most worn whole one, since a line
may be lost. It takes its wear here too, so a fish costs the same however the
play ends, a reload and a log-out among them.

THE PLAY
--------
A round is a beat. The fish runs or rests (`RUN_CHANCE`), and one opposed test
(core book, page 45 of the PDF), Fishing against the species' `fight`, says
how much of it the angler feels: won, which of the two it is; not won, one
line for both, word for word (Fishing Design G2). A fumble snags the line on
the bottom and parts it, before any answer (FQ7).

              it rests                    it runs
    reel      line is gained              over the line's `holds_siz`: it parts;
                                          else it holds, and the fish is harmed
    slack     the hook comes loose,       the line is spared
              and the fish is gone

An answer counts at once, but the next round waits for its beat, so quick
fingers gain no time. No answer in a round is `slack`. After the species'
`stamina` in rounds the fish has no run left: a `reel` in the last round lands
it, and after a `slack` there is one round more, at rest and with no test, to
do it in. So no fish is landed by an angler who does nothing.

The harm is the worst that was done to it: *whole* when it was never reeled
against a run, *torn* when it was and had the very SIZ the line holds, and
*bruised* when it was lighter.

The play teaches nothing: the strike has just taught, and the skill's gate is
shut for longer than a fish has rounds with a test in them.

THE LOG
-------
A cast is one `gather` line, written when it ends (`_log`; FID12): a landed
fish with its four numbers, and anything else with what was `spent`. A cast
that a reload or a log-out ended writes none.
"""

import random
from bisect import bisect_left
from dataclasses import dataclass
from typing import Optional

from evennia.prototypes.spawner import spawn
from evennia.utils import logger
from evennia.utils.utils import delay

from world import activity_log, decay, skill_base, timed_actions
from world.fish_data import SPECIES
from world.gametime_utils import get_season, get_time_of_day
from world.skillcheck import ATTACKER, FUMBLE, opposed_check, skill_check
from world.weather import get_current_weather

# What the hour, or the weather, that a species likes adds to the bite test.
LIKED = 20

# The heaviest fish in kilograms at SIZ 1, 2, 3 ... 7; anything above is 8.
SIZ_LADDER = (0.25, 0.5, 1, 2, 4, 8, 16)

# The three bands of size, the largest SIZ in the first two, and how much
# hunger a fish of each restores.
SMALL, MIDDLING, LARGE = "small", "middling", "large"
SMALL_TO, MIDDLING_TO = 2, 4
FILL = {SMALL: 10, MIDDLING: 20, LARGE: 30}

# The same for what is made of a fish, by the prototype it is made as. The
# middling fill is the prototype's own `restore_amount` too, for a fish that
# was spawned and never landed.
MADE_FILL = {
    "dried_fish": {SMALL: 15, MIDDLING: 25, LARGE: 40},
    "roast_fish": {SMALL: 20, MIDDLING: 40, LARGE: 60},
}

# What one hooked fish takes from a line's `condition`, landed or lost (FID8,
# FI-T11's STOPP 0). A cast and a nibble take nothing: the worm pays for those.
LINE_WEAR = 10

# How hard the catch was on the fish, and the share of its fresh span
# (`shelf_life`) that has gone when it is landed.
HARM = {"whole": 0.0, "bruised": 0.25, "torn": 0.5}

# The wait (FI-T14's STOPP 0; starting values). In a simulation of the four
# seasons with a worm to a cast, an angler at 22 who strikes at every sign had
# a take in under two minutes, for 3.2 worms; one at 60 who reads them, in
# under one, for 1.2.
BEAT = 8                 # real seconds, and so the window for a strike (FQ2)
BEATS = 8                # the most in one cast
SIGN_CHANCE = 1 / 3      # a fish comes, on each beat but the first
CLEAR_AT = 40            # Fishing at which the two signs read apart: *patient*

# The play (FI-T16's STOPP 0; a starting value).
RUN_CHANCE = 1 / 2

# The slot's key, and the water of every ground there is (FD1).
KEY = "fish"
WATER = "salt"

NIBBLE, TAKE = "nibble", "take"
RUNS, RESTS = "runs", "rests"
REEL, SLACK = "reel", "slack"

NO_GROUND = "There is no feeding ground here. Look for one along the shore."
NO_LINE = "You have no line to fish with."
WORN_LINE = "Your {name} is worn through. A length of twine would mend it."
NO_BAIT = "You have nothing to bait the hook with."

CAST = "You bait the hook and throw the line out over the edge."
CAST_ROOM = "$You() $conj(cast) a line out over the water."
# True in any season, hour and weather, and on shingle, sand and rock. None
# speaks of the tide, which the game does not have, nor of light.
QUIET = (
    "The swell lifts the line and lets it down again.",
    "A wave runs up, breaks and draws back hissing.",
    "The twine is wet and cold between your fingers.",
    "You take in a little slack and let it out again.",
    "Salt stings in a crack in your thumb.",
    "Nothing yet. You shift your weight and wait.",
)
UNCLEAR = "Something stirs on the line."
CLEAR = {
    NIBBLE: "The line trembles twice against your finger and lies still.",
    TAKE: "The line draws tight and slides away to one side.",
}
LET_GO = (
    "The line goes slack. Whatever it was has taken the worm, and you draw in "
    "a bare hook."
)
NOTHING = "Nothing takes. You draw in the line, and the hook is bare."
EMPTY = "Nothing is stirring here for now."
STOPPED = "You draw in your line. The worm has come off the hook."

# The strike (FI-T15's STOPP 0).
NOT_OUT = "You have no line in the water."
STILL = "Nothing pulls at the line. You leave it where it is."
ON_ALREADY = "You already have a fish on the hook."
BARE = "You strike, and the line comes in light. The hook is bare."
HOOKED = "You strike, and the line comes alive in your hands."
HOOKED_ROOM = "$You() $conj(jerk) back on a line, and it draws tight."
HEAVY = "It is a heavy one."
AWAY = "The line jerks once and goes light. The fish is gone."

# The play (FI-T16).
PLAIN = {
    RUNS: "The fish runs, and the twine burns out between your fingers.",
    RESTS: "The pull eases, and the fish hangs still on the line.",
}
DIM = "The line shivers in your hands."
TIRED = "The fish has no strength left to run. It hangs still on the line."
NO_FISH = "There is no fish on your line."
ANSWERED = "You have answered it. Wait and feel what it does next."
GAINED = "You draw in line, hand over hand, and it comes closer."
HELD = "You haul against it. The line holds, but it goes hard with the fish."
PARTED = (
    "You haul against it, and the line parts. The fish is gone, and your "
    "{name} with it."
)
LET_RUN = "You let the line run. It hisses out, and slows."
LOOSE = "The line hangs loose, and the hook comes away. The fish is gone."
SNAGGED = (
    "The fish bores down deep. The line snags on the bottom and parts, and "
    "your {name} is lost."
)
LANDED = "You lift {fish} over the edge. {size}"
LANDED_ROOM = "$You() $conj(lift) {fish} over the edge, a large one."
FAULT = (
    "You reach for the fish, but something goes wrong and you come away "
    "empty-handed."
)


@dataclass(slots=True, eq=False)
class Sign:
    """What stirs on the line now: `strike` reads it."""

    kind: str       # NIBBLE or TAKE
    species: str    # a key of `fish_data.SPECIES`
    bite: dict      # the bite test, as `skillcheck.skill_check` gives it


@dataclass(slots=True, eq=False)
class _Cast:
    """One cast, in `angler.ndb.fishing`. In memory only, as the slot is."""

    marker: object
    bait: str                      # what is on the hook: the bait tag's key
    ground: object                 # the ground it was thrown at
    spent: list                    # what the cast has cost, by key, for the log
    left: int = BEATS              # beats not yet begun
    sign: Optional[Sign] = None    # what stands on this beat
    said: Optional[str] = None     # the last quiet line, not said twice running
    hooked: Optional[dict] = None  # the fish on the hook, as `measure` gave it
    line: Optional[object] = None  # the line it is on, from the strike
    rounds: int = 0                # rounds before it is spent
    move: Optional[str] = None     # RUNS or RESTS; None when it is answered
    damage: str = "whole"          # the worst done to it yet, a key of `HARM`


def eligible(water, season, skill):
    """
    The species an angler can meet here and now.

    Args:
        water (str): what the ground's water is, `salt` for the sea.
        season (str): `gametime_utils.get_season()`.
        skill (int): the angler's Fishing, per cent.

    Returns:
        tuple of str: keys of `fish_data.SPECIES`, in the table's order;
            empty when nothing here can be met.
    """
    return tuple(
        key
        for key, row in SPECIES.items()
        if row["water"] == water
        and season in row["seasons"]
        and skill >= row["floor"]
    )


def draw(water, season, skill):
    """
    One of the eligible species, by abundance, or None when there is none.
    """
    pool = eligible(water, season, skill)
    if not pool:
        return None
    weights = [SPECIES[key]["abundance"] for key in pool]
    return random.choices(pool, weights=weights)[0]


def bite_modifier(species, time_of_day, weather, bait):
    """
    What the hour, the weather and the bait add to the bite test.

    Args:
        species (str): a key of `fish_data.SPECIES`.
        time_of_day (str): `gametime_utils.get_time_of_day()`.
        weather (str): `weather.get_current_weather()`.
        bait (str or None): the bait's prototype key; one the species'
            row does not name adds nothing.

    Returns:
        int: the modifier for `skillcheck.skill_check`.
    """
    row = SPECIES[species]
    modifier = row["bait"].get(bait, 0)
    if time_of_day in row["times"]:
        modifier += LIKED
    if weather in row["weathers"]:
        modifier += LIKED
    return modifier


def draw_length(species):
    """
    A length in whole centimetres within the species' range, leaning small:
    the shortest is the likeliest and the longest the rarest.
    """
    low, high = SPECIES[species]["length_cm"]
    return round(random.triangular(low, high, low))


def weight_kg(species, length_cm):
    """The weight of a fish of this length, in kilograms to two decimals."""
    grams = SPECIES[species]["factor"] * length_cm**3
    return round(grams / 1000, 2)


def siz_of(kilograms):
    """A fish's SIZ from its weight, 1 to 8 (the ladder above)."""
    return bisect_left(SIZ_LADDER, kilograms) + 1


def measure(species):
    """
    The numbers of one fish of this species, drawn anew at each call.

    Returns:
        dict: `species`, `length_cm`, `weight_kg` and `siz`.
    """
    length = draw_length(species)
    weight = weight_kg(species, length)
    return {
        "species": species,
        "length_cm": length,
        "weight_kg": weight,
        "siz": siz_of(weight),
    }


def band_of(siz):
    """SMALL, MIDDLING or LARGE, by a fish's SIZ."""
    if siz <= SMALL_TO:
        return SMALL
    if siz <= MIDDLING_TO:
        return MIDDLING
    return LARGE


def land(angler, catch, damage):
    """
    Make the fish of a catch and put it in the angler's hands.

    The species' key is its prototype's. The clock starts with the hours the
    harm has used, before the move, as meat's does with its body's
    (`commands/hunting_commands.py`), so the move settles it where it lands.

    A fault before the move deletes the half-made fish and is raised again:
    what the caller has claimed for it is the caller's to give back. A
    `damage` that `HARM` does not name is a KeyError, and nothing is spawned.

    Args:
        angler (Character): who gets it, or whose feet it lies at.
        catch (dict): what `measure` returned.
        damage (str): a key of `HARM`.

    Returns:
        tuple: the fish, and what `Character.receive_or_set_down` set down --
            the fish in a list, or an empty list when it is in the hands. The
            caller says so after its own line.
    """
    used = HARM[damage]
    fish = spawn(catch["species"])[0]
    try:
        fish.species = catch["species"]
        fish.length_cm = catch["length_cm"]
        fish.weight_kg = catch["weight_kg"]
        fish.siz = catch["siz"]
        fish.damage = damage
        fish.restore_amount = FILL[band_of(catch["siz"])]
        decay.start(fish, used=used * fish.shelf_life)
    except Exception:
        fish.delete()
        raise
    return fish, angler.receive_or_set_down([fish])


def hand_down(fish, made):
    """
    Give what is made of a fish that fish's size, and the fill that goes with
    it (`MADE_FILL`). The harm is not handed down: it is hours, and they are
    in the raw fish's age. A fish that was never landed has no size to give,
    and what is made of it keeps its prototype's fill.

    Args:
        fish (Fish): the raw one.
        made (Fish): the dried or the roast one, just spawned.
    """
    if fish.siz is None:
        return
    kind = made.tags.get(category="from_prototype")
    fill = MADE_FILL[kind][band_of(fish.siz)]
    made.siz = fish.siz
    made.restore_amount = fill


# --- The wait (FI-T14) --------------------------------------------------------


def ground_in(room):
    """The first fishing ground in the room, or None."""
    for obj in room.contents if room else ():
        if obj.is_typeclass("typeclasses.resources.FishingGround", exact=False):
            return obj
    return None


def lines_of(angler):
    """What the angler carries that can hold a fish: whatever has `holds_siz`."""
    return [obj for obj in angler.contents if obj.db.holds_siz is not None]


def bait_of(angler):
    """The first bait the angler carries, or None: a tag in category `bait`."""
    for obj in angler.contents:
        if obj.tags.get(category="bait"):
            return obj
    return None


def refusal(angler):
    """
    Why this angler cannot have a line out here, or None when nothing hinders.

    The place first, then the tackle. Asked at the cast, again at each beat
    and at the strike. The bait is the cast's own question: once the line is
    out, it is on the hook.
    """
    if ground_in(angler.location) is None:
        return NO_GROUND
    lines = lines_of(angler)
    if not lines:
        return NO_LINE
    if all(line.is_broken for line in lines):
        return WORN_LINE.format(name=lines[0].get_display_name(angler))
    return None


def cast(angler):
    """
    Bait the hook, throw out the line and begin the wait, or say why not.

    The slot is asked last, by `timed_actions.start`, which says what the
    angler is busy with. An angler who is busy and has no bait hears that too:
    the last worm may be the one on the hook. Nobody hears of a cast that did
    not begin, and it costs no worm.

    Returns:
        bool: True when the line is out.
    """
    reason = refusal(angler)
    if reason:
        angler.msg(reason)
        return False
    bait = bait_of(angler)
    if bait is None and not timed_actions.is_busy(angler):
        angler.msg(NO_BAIT)
        return False
    marker = timed_actions.start(
        angler, KEY, BEAT, _beat, label="fishing", interrupt_msg=STOPPED,
        on_interrupt=_cut_short,
    )
    if marker is None:
        return False
    angler.ndb.fishing = _Cast(
        marker, bait.tags.get(category="bait"), ground_in(angler.location), [bait.key]
    )
    bait.delete()
    angler.msg(CAST)
    angler.location.msg_contents(CAST_ROOM, from_obj=angler, exclude=angler)
    return True


def _cast_of(angler):
    """The angler's live cast, waiting or with a fish on, or None."""
    note = angler.ndb.fishing
    if note is None or not timed_actions.is_current(angler, note.marker):
        return None
    return note


def sign_of(angler):
    """
    The sign that stands on this angler's line now, or None: no line out, a
    quiet beat, or a cast that is over.
    """
    note = _cast_of(angler)
    return note.sign if note else None


def strike(angler):
    """
    Strike at what stirs on the line, and say what came of it.

    The numbers are drawn before the stock is touched, so a fault in the draw
    costs the ground no fish.

    Args:
        angler (Character): who strikes. The command has asked the body's bars.
    """
    note = _cast_of(angler)
    if note is None:
        angler.msg(NOT_OUT)
        return
    if note.hooked is not None:
        angler.msg(ON_ALREADY)
        return
    reason = refusal(angler)
    if reason:
        _end(angler, note, reason)
        return
    sign = note.sign
    if sign is None:
        angler.msg(STILL)
        return

    catch = measure(sign.species)
    if sign.kind == NIBBLE:
        _end(angler, note, BARE)
        return
    if not ground_in(angler.location).harvest():
        _end(angler, note, f"{BARE} {EMPTY}")
        return

    timed_actions.claim(angler, note.marker)
    note.sign, note.hooked = None, catch
    note.rounds = SPECIES[catch["species"]]["stamina"]
    whole = [line for line in lines_of(angler) if not line.is_broken]
    note.line = min(whole, key=lambda line: line.condition)
    note.line.apply_wear(LINE_WEAR)
    note.marker = timed_actions.start(
        angler, KEY, BEAT, _round, label="playing a fish", interrupt_msg=AWAY,
        on_interrupt=_cut_short,
    )
    # Never routine: each costs a worm and a fish of a stock that is shared.
    learnt = angler.attempt_skill_improvement("fishing", sign.bite)
    angler.msg(f"{HOOKED} {HEAVY}" if _too_heavy(note) else HOOKED)
    angler.location.msg_contents(HOOKED_ROOM, from_obj=angler, exclude=angler)
    text = angler._improvement_feedback(learnt)
    if text:
        angler.msg(text)
    _fish_moves(angler, note)


# --- The end of a cast (FI-T16) -----------------------------------------------


def _end(angler, note, text, parted=False):
    """
    The cast is over with nothing landed: empty the slot, log it and say so.

    A hooked fish is not given back to the ground (FQ8).

    Args:
        angler (Character): who had the line out.
        note (_Cast): the live cast.
        text (str): what the angler reads; `{name}` is the line's.
        parted (bool): True when the line is lost with the fish.
    """
    timed_actions.claim(angler, note.marker)
    if parted:
        note.spent.append(note.line.key)
        text = text.format(name=note.line.get_display_name(angler))
        note.line.delete()
    _log(angler, note, spent=note.spent)
    angler.msg(text)
    if not parted:
        _tell_wear(angler, note)


def _cut_short(angler):
    """A move or `stop` ended the cast, which `interrupt` has said already."""
    note = angler.ndb.fishing
    _log(angler, note, spent=note.spent)
    _tell_wear(angler, note)


def _log(angler, note, fish=None, **fields):
    """
    The cast's one line (FID12): the ground, the species if one was hooked,
    and the fish if one was landed.
    """
    activity_log.record(
        "gather",
        angler,
        command="fish",
        node=note.ground.key,
        prototype=note.hooked["species"] if note.hooked else None,
        yields=[fish.key] if fish else [],
        success=fish is not None,
        **fields,
    )


def _tell_wear(angler, note):
    """Say so when the fish wore out the line it was on. In the wait none is."""
    line = note.line
    if line is not None and line.location == angler and line.is_broken:
        angler.msg(WORN_LINE.format(name=line.get_display_name(angler)))


# --- The play (FI-T16) --------------------------------------------------------


def reel(angler):
    """Answer the hooked fish by drawing in line. The command asks the body."""
    _reply(angler, REEL)


def slack(angler):
    """Answer the hooked fish by giving it line."""
    _reply(angler, SLACK)


def _reply(angler, how):
    """An answer the angler gave, or why there is nothing to answer."""
    note = _cast_of(angler)
    if note is None:
        angler.msg(NOT_OUT)
    elif note.hooked is None:
        angler.msg(NO_FISH)
    elif not _on_the_line(angler, note):
        _end(angler, note, AWAY)
    elif note.move is None:
        angler.msg(ANSWERED)
    else:
        _answer(angler, note, how)


def _too_heavy(note):
    """Whether the hooked fish parts the line when it is reeled on a run."""
    return note.hooked["siz"] > note.line.db.holds_siz


def _on_the_line(angler, note):
    """
    Whether the fish can still be played: the angler at the ground, with the
    line it is on. A line put down or given away takes the fish with it.
    """
    return (
        note.line.location == angler and note.ground.location == angler.location
    )


def _round(angler, marker):
    """
    One beat of the play: close the round that was, and begin the next.

    Args:
        angler (Character): who has a fish on.
        marker (object): the token `timed_actions.start` minted at the strike.
    """
    if not timed_actions.is_current(angler, marker):
        return
    note = angler.ndb.fishing
    if not _on_the_line(angler, note):
        _end(angler, note, AWAY)
        return
    if note.move is not None:
        _answer(angler, note, SLACK)
    if timed_actions.is_current(angler, marker):
        _fish_moves(angler, note)
    if timed_actions.is_current(angler, marker):
        delay(BEAT, _round, angler, marker)


def _fish_moves(angler, note):
    """
    What the fish does this round, told as well as the angler feels it.

    The test is physical (W3.1), as the bite test is. A spent fish asks none.
    """
    if note.rounds <= 0:
        note.move = RESTS
        angler.msg(TIRED)
        return
    felt = opposed_check(
        skill_base.value_of(angler, "fishing"),
        SPECIES[note.hooked["species"]]["fight"],
        attacker_mod=angler.physical_modifier(),
    )
    if felt["attacker"]["result"] == FUMBLE:
        _end(angler, note, SNAGGED, parted=True)
        return
    note.move = RUNS if random.random() < RUN_CHANCE else RESTS
    angler.msg(PLAIN[note.move] if felt["winner"] == ATTACKER else DIM)


def _answer(angler, note, how):
    """
    What `reel` or `slack` does to a fish that runs or rests (the table above).
    """
    move, note.move = note.move, None
    note.rounds -= 1
    if how == SLACK:
        if move == RESTS:
            _end(angler, note, LOOSE)
        else:
            angler.msg(LET_RUN)
        return
    if move == RUNS:
        if _too_heavy(note):
            _end(angler, note, PARTED, parted=True)
            return
        at_the_limit = note.hooked["siz"] == note.line.db.holds_siz
        note.damage = "torn" if at_the_limit else "bruised"
        angler.msg(HELD)
    elif note.rounds > 0:
        angler.msg(GAINED)
    if note.rounds <= 0:
        _bring_in(angler, note)


def _bring_in(angler, note):
    """
    Land the fish that was played, and say so.

    A fault in the making gives the ground its fish back, up to what it holds:
    one may have come back since the strike.
    """
    timed_actions.claim(angler, note.marker)
    ground = note.ground
    try:
        fish, set_down = land(angler, note.hooked, note.damage)
    except Exception:
        ground.available = min(ground.max_yield, ground.available + 1)
        logger.log_trace()
        _end(angler, note, FAULT)
        return
    _log(
        angler,
        note,
        fish,
        species=fish.species,
        length_cm=fish.length_cm,
        weight_kg=fish.weight_kg,
        damage=fish.damage,
    )
    band = band_of(fish.siz)
    name = fish.get_numbered_name(1, angler, return_string=True)
    angler.msg(LANDED.format(fish=name, size=fish.SIZE_LINES[band]))
    if set_down:
        angler.msg(angler.set_down_message(set_down))
    _tell_wear(angler, note)
    if band == LARGE:
        angler.location.msg_contents(
            LANDED_ROOM.format(fish=name), from_obj=angler, exclude=angler
        )


def _beat(angler, marker):
    """
    One beat of the wait. Sets the next while the wait goes on.

    The sign of the beat before is over when this one begins. Every way out
    empties the slot before it says anything, as `_rest_tick`'s do.

    Args:
        angler (Character): who has the line out.
        marker (object): the token `timed_actions.start` minted for the cast.
    """
    if not timed_actions.is_current(angler, marker):
        return
    note = angler.ndb.fishing
    past, note.sign = note.sign, None

    over = refusal(angler)
    if over is None and past is not None and past.kind == TAKE:
        over = LET_GO
    if over is None and note.left <= 0:
        over = NOTHING
        if ground_in(angler.location).get_available() <= 0:
            over = f"{NOTHING} {EMPTY}"
    if over is not None:
        _end(angler, note, over)
        return

    if note.left < BEATS and random.random() < SIGN_CHANCE:
        note.sign = _fish_comes(angler, note.bait)
    note.left -= 1
    if note.sign is not None:
        angler.msg(_told(note.sign, skill_base.value_of(angler, "fishing")))
    else:
        note.said = random.choice([line for line in QUIET if line != note.said])
        angler.msg(note.said)
    delay(BEAT, _beat, angler, marker)


def _fish_comes(angler, bait):
    """
    A fish at the bait: drawn, and tested once.

    The test is physical (W3.1): it takes the angler's load, weariness and
    wounds, as `hunt`'s does.

    Args:
        angler (Character): who has the line out.
        bait (str): what is on the hook, as `bite_modifier` takes it.

    Returns:
        Sign or None: None when the ground is empty, or holds no species this
            angler can meet in this season.
    """
    if ground_in(angler.location).get_available() <= 0:
        return None
    skill = skill_base.value_of(angler, "fishing")
    species = draw(WATER, get_season(), skill)
    if species is None:
        return None
    bite = skill_check(
        skill,
        bite_modifier(species, get_time_of_day(), get_current_weather(), bait)
        + angler.physical_modifier(),
    )
    return Sign(TAKE if bite["success"] else NIBBLE, species, bite)


def _told(sign, skill):
    """The sign in words, as clear as the angler's skill makes it (G2)."""
    return CLEAR[sign.kind] if skill >= CLEAR_AT else UNCLEAR

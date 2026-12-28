# world/thermal.py
"""
Thermal comfort model: clothing vs climate.

This module is pure logic with no global ticker of its own. It exposes:

    thermal_regime(room)            -> "cold" | "temperate" | "hot"
    thermal_stress(regime, warmth)  -> (cold_stress, heat_stress)
    worn_warmth(character)          -> int
    radiant_warmth(room)            -> int
    comfort_of(character)           -> Comfort(word, side, stacks)

`comfort_of` is the one reading of how warm a body is (Cold and Heat THD2):
the room's regime against the worn warmth, now, and what a fire in the room
takes off the cold (THD4). `status` prints its word, and
`apply_thermal_stress` turns it into stacks on two silent buffs (ColdStress /
HeatStress), so the word and the cost cannot part. The survival ticker applies
it each tick before it drains, and once more if the tick changed how wet the
body is, so what a reading says is what the next tick will charge. It also
tells the player when the word gets worse and when it lets go (KP1, THD7), so
the line comes from the tick, `wear`, `remove`, `repair` and a fire that is lit
or put out (`apply_to_room`), and never from a step. Clothing pieces only carry
a db.warmth value — there are no per-garment buffs.

Design: the *penalty depends on the gap* between how warmly you are dressed and
what the climate demands. Warmth helps in cold, hurts when overdressed, and the
mismatch is graded — full winter gear is penalised in a temperate room, just
less than in a hot one. All numbers below are tunable; start conservative and
adjust empirically.
"""

from typing import NamedTuple

from evennia.utils import logger

from world import wet

# Per-regime comfort band (lo, hi) of worn warmth. A character is comfortable
# (zero stress) while their summed warmth sits within [lo, hi] inclusive; below
# lo they take cold stress, above hi heat stress, each graded by the gap.
#
#   lo == the warmth the climate demands. This is the old THERMAL_LOADS cold_load
#         unchanged, so cold-side behaviour is identical to before.
#   hi == the warmth tolerated before overheating. Replaces the old flat
#         COMFORT_MARGIN, which -- being regime-independent -- punished a correctly
#         dressed character: in cold you needed warmth 4 to stop shivering, yet a
#         flat margin of 2 meant that same warmth already overheated you, so no
#         outfit ever reached zero stress and a full winter kit (warmth ~7)
#         heat-stressed in the snow. A regime-relative ceiling fixes both.
#
# All numbers are tunable; start conservative and adjust empirically. Keep
# lo <= hi per regime, or the band is empty and every warmth value stresses.
COMFORT_BANDS = {
    #            (lo, hi)
    "cold":      (4, 8),   # needs real insulation; tolerates heavy layering
    "temperate": (1, 4),   # a light layer is comfortable; wide, forgiving band
    "hot":       (0, 1),   # comfortable near-naked; overheats fast under layers
}


# The word for each side at one, two and three or more stacks (THD1). They say
# discomfort and not danger: *freezing*, *heat-sick* and *exposed* are kept for
# the reserve that can run out (Temperature Design KP3, KP4), which is not built.
COMFORTABLE = "comfortable"
WORDS = {
    "cold": ("chilly", "cold", "very cold"),
    "heat": ("warm", "hot", "sweltering"),
}

# What each side costs, as the player reads it: the two rates its buff
# multiplies (world/survival_buffs.py). In words, never a number (KQ6).
COSTS = {
    "cold": "you hunger and tire faster",
    "heat": "you thirst and tire faster",
}

# The line for each of WORDS, told when the state gets worse, and the one for
# each side when it is over (KP1, THD7; Tone Guide section 5). They speak of
# the body and promise no cost there is none of.
WORSE = {
    "cold": (
        "Gooseflesh rises on your arms.",
        "The cold has found its way in, and you hunch against it.",
        "You are shivering, and you cannot stop.",
    ),
    "heat": (
        "You are too warm in what you wear.",
        "Sweat runs down your back.",
        "The heat sits on your chest, and every breath is heavy.",
    ),
}
RELIEF = {
    "cold": "The cold lets go of you.",
    "heat": "The heat lets go of you.",
}

# What others read of a body at the last word of its side, and at no other
# (KP2, THD6): a word for every step would stand under most people. The part
# of `look`'s text after *She is* (`Character.get_display_desc`).
SEEN = {
    "cold": "shivering, blue about the lips",
    "heat": "flushed and running with sweat",
}


class Comfort(NamedTuple):
    """How warm a body is: `side` is "cold", "heat" or None in comfort."""
    word: str
    side: str | None
    stacks: int

    @property
    def step(self):
        """Which of its side's words it is, from 1; 0 in comfort. The last
        word holds every count past it."""
        return min(self.stacks, len(WORDS[self.side])) if self.side else 0

    @property
    def cost(self):
        """What it costs, in words; "" in comfort."""
        return COSTS.get(self.side, "")

    @property
    def seen(self):
        """What others read after *She is*; "" but at the last word."""
        if self.side is None or self.step < len(WORDS[self.side]):
            return ""
        return SEEN[self.side]


def thermal_regime(room):
    """
    Determine the thermal regime a character in `room` experiences.

    Priority (most specific wins):
        1. room.db.thermal_regime  -- explicit microclimate pin (heated tavern
           -> "hot", frozen glade -> "cold").
        2. is_indoor               -- sheltered with no pin -> always temperate.
        3. effective room_states   -- derived from pinned-or-current season and
           weather. 'clear' is never present here, so we test only the regime-
           bearing states.

    Returns:
        str: "cold", "temperate", or "hot". A None room is treated as temperate.
    """
    if room is None:
        return "temperate"

    pinned = room.db.thermal_regime
    if pinned:
        return pinned

    if room.db.is_indoor:
        return "temperate"

    states = set(room.room_states)  # effective season + weather, honours pins

    # Snow can fall in autumn too, so snowing implies cold regardless of season.
    if "winter" in states or "snowing" in states:
        return "cold"
    # MVP: summer is hot regardless of weather. A future refinement could require
    # clear skies for peak heat, or soften hot when it is raining/foggy.
    if "summer" in states:
        return "hot"
    return "temperate"


def thermal_stress(regime, worn_warmth):
    """
    Convert (regime, worn warmth) into one-sided cold and heat stress values.

    Each regime defines a comfort band [lo, hi] of worn warmth: dress below it
    and you take cold stress, above it heat stress, inside it neither. A
    correctly dressed character is therefore comfortable, and the two are
    mutually exclusive whenever the band is non-empty. These become buff stacks
    in the survival ticker (Task A.3).

    Returns:
        tuple[int, int]: (cold_stress, heat_stress).
    """
    # Unknown regime -> a permissive band (never stress) is the safe failure mode
    # in a live game; thermal_regime only ever returns the three keys above.
    lo, hi = COMFORT_BANDS.get(regime, (0, 999))
    cold_stress = max(0, lo - worn_warmth)            # underdressed for the climate
    heat_stress = max(0, worn_warmth - hi)            # overdressed for the climate
    return cold_stress, heat_stress


# What a body counts as that is soaked and wears nothing that warms: one stack
# colder than a dry one (Wet Decomposition OQ-WT1).
SOAKED_AND_BARE = -1


def worn_warmth(character, dry=False):
    """
    Sum the effective warmth of everything `character` is currently wearing.

    Each piece contributes warmth * condition/100 -- a worn-out garment insulates
    less, and one worn to 0 not at all (Cold and Heat THD5). Covered layers
    count: a shirt under a coat still insulates. Garments with no warmth
    contribute 0; garments with no condition (a plain contrib
    garment, not a ClothingWithBuffs) default to full condition, so an item that
    predates the condition system is never penalised. Works whether or not the
    clothing contrib's typeclasses are installed -- get_worn_clothes only inspects
    db.worn.

    Rounding is done once, on the *total*: each garment's fractional contribution
    is summed first, so several lightly-insulating worn pieces still stack to a
    sensible whole (two warmth-1 garments at 49% give round(0.98) = 1, not 0+0).

    Wet clothes warm less: the total is multiplied by `wet.warmth_left` before
    it is rounded (WTD3). A share of nothing is nothing, so a soaked body that
    wears nothing that warms has a count of its own, SOAKED_AND_BARE, the one
    answer below 0. One garment that still warms at all keeps it off.

    Args:
        dry (bool): reckon as if the body were dry.
    """
    # Lazy import keeps this module import-light (mirrors weather.py's pattern).
    from evennia.contrib.game_systems.clothing.clothing import get_worn_clothes

    total = 0
    for garment in get_worn_clothes(character):
        condition = garment.db.condition
        if condition is None:      # 0 is worn out, not whole
            condition = 100
        total += (garment.db.warmth or 0) * condition / 100
    if dry:
        return round(total)
    if not total and wet.step_of(character) == len(wet.WORDS):
        return SOAKED_AND_BARE
    return round(total * wet.warmth_left(character))


def radiant_warmth(room):
    """
    The stacks of cold that what burns in `room` takes from everyone in it:
    the strongest `radiant_warmth()` of the things that stand there, 0 for
    none or for no room.

    The strongest and not the sum: two fires do not dress anyone. Any thing
    with the method is asked (`typeclasses/fire.py` has it, and a hearth in a
    house can), and one without it answers nothing.
    """
    if room is None:
        return 0
    warmth = 0
    for thing in room.contents:
        radiant = getattr(thing, "radiant_warmth", None)
        if callable(radiant):
            warmth = max(warmth, radiant())
    return warmth


def comfort_of(character):
    """
    How warm `character` is now: the word, the side and the stacks.

    Computed from the room and the clothes each time it is asked for. The buffs
    are not read: they are set at the tick and when a garment goes on or off,
    and not at a step through a door, so they can be ten minutes old.

    A fire takes from the cold alone (THD4): added to the worn warmth it would
    overheat a clothed cook in spring. This writes nothing of its own, but a
    fire is asked, and one that rain or snow falls on goes out, unheard, at
    any reading (`Fire.read`).

    Returns:
        Comfort: (word, side, stacks); ("comfortable", None, 0) in comfort.
    """
    room = character.location
    cold, heat = thermal_stress(thermal_regime(room), worn_warmth(character))
    if cold:
        cold = max(0, cold - radiant_warmth(room))
    side, stacks = ("cold", cold) if cold else ("heat", heat)
    if not stacks:
        return Comfort(COMFORTABLE, None, 0)
    words = WORDS[side]
    return Comfort(words[min(stacks, len(words)) - 1], side, stacks)


def apply_thermal_stress(character):
    """
    Recompute and apply the character's thermal stress buffs.

    Called by the survival ticker each tick (before gauges deplete, and again
    if the wet moved to another word), and by the clothing wear/remove hooks,
    `repair` and `apply_to_room` for immediate feedback. Sets ColdStress and
    HeatStress to the exact stack counts of `comfort_of`. Either may be zero, in
    which case that buff is removed. Then the player is told, if there is
    something to tell (`_tell_change`).
    """
    from world.survival_buffs import ColdStress, HeatStress

    comfort = comfort_of(character)
    _set_stress(character, ColdStress, comfort.stacks if comfort.side == "cold" else 0)
    _set_stress(character, HeatStress, comfort.stacks if comfort.side == "heat" else 0)
    _tell_change(character, comfort)


def apply_to_room(room):
    """
    Apply it to every player in `room`, when a fire there has been lit or put
    out. Call it after the fire's own line, so the cold is heard to let go
    because of it. Their panels follow, once the reactor has turned (THD8).

    Only one with a player, as at the tick: a creature has no buffs, and a
    statue does not tick. A fault in one is logged and keeps no other from
    being told.
    """
    # Imported here, as `weather` does it: client_state imports this module.
    from world import client_state

    for character in room.contents:
        if not character.has_account:
            continue
        try:
            apply_thermal_stress(character)
        except Exception:
            logger.log_trace(f"thermal.apply_to_room: {character.dbref} was not reckoned")
        client_state.push_soon(character, "survival")


def _tell_change(character, comfort):
    """
    One line when `comfort` is worse than what was told last, and one when it
    is over (KP1, THD7). A milder word on the way back is silent, and so is
    the same word tick after tick. The other side is always worse.

    What was told last is `ndb.comfort_told`. Empty reads as comfortable, so a
    body that is cold after a reload is told once more and not never;
    `Character.at_post_puppet` empties it, since ndb outlives a logout.

    Two are not told, and nothing counts as told, so the next tick tells them:
    a dying body, whose clothes come off one by one on the way to its corpse,
    and a character still in the creation menu.
    """
    if character.ndb._dying or character.db.chargen_complete is False:
        return
    last = character.ndb.comfort_told or Comfort(COMFORTABLE, None, 0)
    character.ndb.comfort_told = comfort
    if comfort.side is None:
        if last.side is not None:
            character.msg(f"|g{RELIEF[last.side]}|n")
    elif comfort.side != last.side or comfort.step > last.step:
        character.msg(f"|y{WORSE[comfort.side][comfort.step - 1]}|n")


def _set_stress(character, buffclass, stacks):
    """
    Set a stress buff to an exact stack count.

    buffs.add() *increments* stacks on an existing buff (verified against the
    contrib), so we always remove() first to reset, then add() the fresh count.
    remove() no-ops if absent. Stress of 0 leaves the buff removed. The buffs are
    silent, so the per-tick remove/add churn produces no message spam.
    """
    character.buffs.remove(buffclass.key)
    if stacks >= 1:
        character.buffs.add(buffclass, stacks=stacks)

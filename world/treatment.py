"""
Treatment: First Aid's rule (Healing Decomposition §10, Task HL-T9; Combat
Design §4.4, HL1, HL5, HL6, HL7; *Legend* core pp. 50-51).

The rule before the command (Healing Decomposition §2, the fourth choice):
this module says which row a location is on, what refuses it, what the test
is and what each outcome does to the body. `treat` (HL-T10) is built around
it -- the search, the time, the material, the lines -- and calls
`row_for` when a treatment begins and `first_aid` when its time is out, so
the row that applies is the row that applies then (TR2).

THE ROWS (HL7, 1; p. 50)
- `MAJOR`: a location whose clock runs. A won test stops the clock and gives
  no Hit Points; it stabilises and wakes no one (choice 2b: the stored time
  of a wound's unconsciousness decides, `wounds.stop_clock`).
- `SERIOUS`: a location at 0 Hit Points or below with no clock. A won test
  gives one Hit Point, the limb's use (`wounds.restore_use`, HL7, 4) and
  wakes the body if this location knocked it out (`wounds.knocked_out_by`).
- `INJURED`: a location hurt and above 0. A won test gives 1D3 Hit Points,
  1D3 + 1 on a critical.
- `UNCONSCIOUS`: `location` None, for a body a wound keeps out with nothing
  else to treat. A won test wakes it (`wounds.revive`) and marks nothing.

WHAT REFUSES, a reason apiece that the caller turns into a line (HL12):
`UNHURT`; `TENDED`, a location marked by a won test until it is whole
(HL7, 2; p. 50), whatever row it would be on; `MAIMED`, *maimed* or
*severed* with no clock, which is surgery's (HL9); and `STARVING` (HL7, 5):
on a Starving or Dehydrated body (`healing.is_blocked`, which reads
`healing.BLOCKING`) the Injured row, and the Serious row when it has
nothing but its Hit Point to give -- no *disabled* to take and no
unconsciousness of its own to end (choice 2a). Starvation's own Serious
Wound sets neither (WN5), and a row that gave nothing would mark the
location and keep its point from it until it was whole.

THE TEST (HL5, HL6): `first_aid` at +0 with no floor, the healer's
`physical_modifier()` whole (WN7's reason: one reader), `SELF_PENALTY` on
oneself (p. 50) and `CLOTH_PENALTY` for cloth (p. 50, *strips of cloth
hastily torn from a dirty tunic*). Physical, so `ROLL_SITES` counts it
(tests/test_encumbrance.py).

ONLY A WON TEST marks the location (HL7, 2) and teaches (HL6, through
`attempt_skill_improvement`, `meaningful` left True). A lost test writes
nothing and may be made again. A fumble is `FUMBLE_DAMAGE` to the treated
location through `Character.apply_health_damage` with no `made` (HL7, 3;
OQ-WN1; Wounds WN-T8, choice B), which pushes.

THE PUSH: `wounds.mend` is a door and pushes nothing (WN-T4); this is its
one caller, and pushes `char` for the patient after a won row
(tests/test_client_state.py, `DOOR_WRITES`). `stop_clock`, `revive`,
`restore_use` and `mark_tended` move nothing in the `char` snapshot, which
shows only what the damage gives (`NOT_PANEL`).

Imports `wounds`, `skillcheck`, `skill_base`, `healing` and `client_state`,
and nothing from `commands/` or `typeclasses/` (§2, the first choice): the
healer's and the patient's own methods are called on the objects.
"""

from random import randint

from world import client_state, healing, skill_base, skillcheck, wounds

# The rows (HL7, 1). The values are what HL-T11 writes as the log's `row`.
INJURED = "injured"
SERIOUS = "serious"
MAJOR = "major"
UNCONSCIOUS = "unconscious"

# The reasons a location is refused (HL12), each a line in `treat` (HL-T10).
UNHURT = "unhurt"
TENDED = "tended"
MAIMED = "maimed"
STARVING = "starving"

SKILL = "first_aid"

# The test's modifiers (HL5; p. 50), added to `physical_modifier()`.
SELF_PENALTY = -10
CLOTH_PENALTY = -20

# What each won row gives (p. 50): 1D3 to an injured location, one more on a
# critical (p. 51); one Hit Point to a Serious Wound.
INJURED_DIE = 3
CRITICAL_BONUS = 1
SERIOUS_POINTS = 1

# A fumble's damage to the treated location (p. 51).
FUMBLE_DAMAGE = 1


def _check(location):
    """Refuse anything but a key of `body.LOCATIONS`, as the doors do."""
    if location not in wounds.LOCATIONS:
        raise ValueError(f"{location!r} is not a key of world.body.LOCATIONS")


def row_for(patient, location):
    """
    The row First Aid would take on `location` of `patient` now, or the
    reason it is refused. Rolls nothing and writes nothing, except that a
    wound's unconsciousness whose time has passed is ended by the first
    reader (`wounds.unconscious`), as everywhere.

    Args:
        patient: the character treated.
        location (str or None): a key of `body.LOCATIONS`; None for the
            unconsciousness.

    Raises:
        ValueError: for any other `location`.

    Returns:
        tuple: (row, None) or (None, reason).
    """
    if location is None:
        if wounds.unconscious(patient):
            return UNCONSCIOUS, None
        return None, UNHURT
    _check(location)
    maxima = wounds.maxima_of(patient)
    damage = wounds.damage_of(patient).get(location, 0) if maxima is not None else 0
    if not damage:
        return None, UNHURT
    if location in wounds.tended_of(patient):
        return None, TENDED
    if location in wounds.clocks_of(patient):
        return MAJOR, None
    state = wounds.states_of(patient).get(location)
    if state in (wounds.MAIMED, wounds.SEVERED):
        return None, MAIMED
    if wounds.hit_points(maxima[location], damage) > 0:
        if healing.is_blocked(patient):
            return None, STARVING
        return INJURED, None
    if (healing.is_blocked(patient) and state != wounds.DISABLED
            and wounds.knocked_out_by(patient) != location):
        return None, STARVING
    return SERIOUS, None


def most_urgent(patient):
    """
    The location `treat` takes when none is named (HL8, 1): the clock with
    the least time left, then a Serious Wound, then the most damage; ties
    in the order of `body.LOCATIONS`. A location `row_for` refuses is passed
    over, so a marked arm does not stand in front of a hurt leg.

    Returns:
        str or None: a location; None when no location can be treated (the
            caller then asks `row_for(patient, None)`).
    """
    clocks = wounds.clocks_of(patient)
    damages = wounds.damage_of(patient)
    ranked = []
    for location in wounds.LOCATIONS:
        row, _reason = row_for(patient, location)
        if row == MAJOR:
            ranked.append(((0, clocks[location]), location))
        elif row == SERIOUS:
            ranked.append(((1, -damages[location]), location))
        elif row == INJURED:
            ranked.append(((2, -damages[location]), location))
    if not ranked:
        return None
    return min(ranked, key=lambda pair: pair[0])[1]


def modifier_for(healer, patient, *, cloth):
    """
    The test's modifier (HL5): the healer's `physical_modifier()` whole,
    `SELF_PENALTY` when the healer is the patient, `CLOTH_PENALTY` for cloth.
    """
    modifier = healer.physical_modifier()
    if healer is patient:
        modifier += SELF_PENALTY
    if cloth:
        modifier += CLOTH_PENALTY
    return modifier


def first_aid(healer, patient, location, *, cloth):
    """
    Make one First Aid test on `location` of `patient` and do what its row
    says (HL7; p. 50). The row is read here, now (TR2).

    Args:
        healer: the character who treats.
        patient: the character treated; may be the healer.
        location (str or None): a key of `body.LOCATIONS`; None for the
            unconsciousness.
        cloth (bool): keyword-only, no default: True when the material is
            `cloth` and not a bandage (HL5).

    Raises:
        ValueError: for any other `location`, before anything is rolled.

    Returns:
        dict: {
            "row": the row taken, or None when refused,
            "refusal": the reason, or None,
            "result": the test's result (`skillcheck` CRITICAL, SUCCESS,
                FAILURE or FUMBLE), or None when refused,
            "points": Hit Points that landed (0 on any row but a won Injured
                or Serious one),
            "improved": what `attempt_skill_improvement` returned, or None,
        }
    """
    row, reason = row_for(patient, location)
    outcome = {"row": row, "refusal": reason, "result": None, "points": 0,
               "improved": None}
    if reason is not None:
        return outcome
    check = skillcheck.skill_check(skill_base.value_of(healer, SKILL),
                                   modifier_for(healer, patient, cloth=cloth))
    outcome["result"] = check["result"]
    if check["result"] == skillcheck.FUMBLE:
        if location is not None:
            patient.apply_health_damage(FUMBLE_DAMAGE, location=location, source=healer)
        return outcome
    if not check["success"]:
        return outcome
    # What the row does besides Hit Points comes first, the points last:
    # `mend` refuses a location whose clock runs, so a Major row that gave
    # points after stopping its clock would show, where one before it would
    # be hidden by the door (HLM32).
    if row == MAJOR:
        wounds.stop_clock(patient, location)
    elif row == SERIOUS:
        wounds.restore_use(patient, location)
        if wounds.knocked_out_by(patient) == location:
            wounds.revive(patient)
    elif row == UNCONSCIOUS:
        wounds.revive(patient)
    points = 0
    if row == INJURED:
        points = randint(1, INJURED_DIE)
        if check["result"] == skillcheck.CRITICAL:
            points += CRITICAL_BONUS
    elif row == SERIOUS and not healing.is_blocked(patient):
        points = SERIOUS_POINTS
    if points:
        outcome["points"] = wounds.mend(patient, location, points)
    if location is not None:
        wounds.mark_tended(patient, location)
    # HL6: a won test teaches; the use is never routine (+0, a bandage and
    # minutes, one won test per location until it is whole), so
    # `meaningful` stays True (TestImprovementCallSiteCensus).
    outcome["improved"] = healer.attempt_skill_improvement("first_aid", check)
    client_state.push(patient, "char")
    return outcome

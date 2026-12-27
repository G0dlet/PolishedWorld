"""
Treatment: First Aid's rule (Healing Decomposition §10, Task HL-T9; Combat
Design §4.4, HL1, HL5, HL6, HL7; *Legend* core pp. 50-51), and surgery's
(§11, Task HL-T12a; HL9; p. 60).

The rule before the command (Healing Decomposition §2, the fourth choice):
this module says which row a location is on, what refuses it, what the test
is and what each outcome does to the body. `treat` (HL-T10) is built around
it -- the search, the time, the material, the lines -- and calls
`row_for` when a treatment begins and `first_aid` when its time is out, so
the row that applies is the row that applies then (TR2).

THE ROWS (HL7, 1; p. 50)
- `MAJOR`: a location whose clock runs, marked or not (ML7). A won test
  stops the clock and gives no Hit Points; it stabilises and wakes no one
  (choice 2b: the stored time of a wound's unconsciousness decides,
  `wounds.stop_clock`).
- `SERIOUS`: a location at 0 Hit Points or below with no clock. A won test
  gives one Hit Point, the limb's use (`wounds.restore_use`, HL7, 4) and
  wakes the body if this location knocked it out (`wounds.knocked_out_by`).
- `INJURED`: a location hurt and above 0. A won test gives 1D3 Hit Points,
  1D3 + 1 on a critical.
- `UNCONSCIOUS`: `location` None, for a body a wound keeps out with nothing
  else to treat. A won test wakes it (`wounds.revive`) and marks nothing.

WHAT REFUSES, a reason apiece that the caller turns into a line (HL12):
`UNHURT`; `TENDED`, a location marked by a won test until it is whole
(HL7, 2; p. 50), on any row but the Major one: a running clock is read
before the mark, so a tended location struck to a Major Wound may be
stabilised, the mark staying and no Hit Points given (ML7; Close Combat
ML-T1); `MAIMED`, *maimed* or *severed* with no clock, which is surgery's
(HL9), read before the mark a stabilised limb has; and `STARVING` (HL7, 5):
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

THE PUSH (Character Panel CL-T1, CLD9): each rule pushes `char` for the
patient once, after its last write, on every won row and every won
operation, so the snapshot shows the mark, the stopped clock, the limb's
use and *maimed* taken with the points. `stop_clock`, `restore_use`,
`mark_tended`, `cure_maimed` and `mend` are doors and push nothing (WN-T4);
the rules call the first four, and `_mend` is `mend`'s one caller, shared
by both rules, which leaves the push to them (tests/test_client_state.py,
`DOOR_WRITES` and `RELAYS`). `revive` moves nothing in the snapshot.

SURGERY (HL9; Healing HL-T12a): `surgery_refusal` says why an operation is
refused -- oneself, the recipe not known, *severed*, a clock running, not
*maimed*, no kit carried, a broken kit -- and `surgery` makes the Healing
test at +0 with `physical_modifier()` whole, wears the kit once whatever
the test gives, and on a won test takes *maimed* (`wounds.cure_maimed`),
with one Hit Point on a critical to a hurt location. A fumble is a lost
test: nothing permanent and no point (HL9, 4; HL-T12a's fifth choice, D,
since a point through the writer would start the clock again at a Major
Wound). `operate` (HL-T12b) is
built around it as `treat` is around First Aid, and `maimed_of` is its
reader when no location is named.

Imports `wounds`, `skillcheck`, `skill_base`, `healing` and `client_state`,
and nothing from `commands/` or `typeclasses/` (§2, the first choice): the
healer's, the patient's and the kit's own methods are called on the objects.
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

# Surgery (HL9; Healing HL-T12a). The skill, and a critical's point to a
# hurt location (p. 60).
SURGERY_SKILL = "healing"
SURGERY_CRITICAL_POINTS = 1

# The reasons an operation is refused (HL9, 2, 3 and 7), each a line in
# `operate` (HL-T12b), in the order `surgery_refusal` asks them.
ONESELF = "oneself"
UNTAUGHT = "untaught"
SEVERED = "severed"
BLEEDING = "bleeding"
NOT_MAIMED = "not_maimed"
NO_KIT = "no_kit"
KIT_BROKEN = "kit_broken"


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
    # The clock before the mark (ML7): the Major row gives no Hit Points,
    # which is what p. 50's *until it has fully healed* measures.
    if location in wounds.clocks_of(patient):
        return MAJOR, None
    # The state before the mark: a stabilised limb is marked and maimed, and
    # *it needs time* is wrong of what only a surgeon mends.
    state = wounds.states_of(patient).get(location)
    if state in (wounds.MAIMED, wounds.SEVERED):
        return None, MAIMED
    if location in wounds.tended_of(patient):
        return None, TENDED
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


def _mend(patient, location, points):
    """
    `wounds.mend`'s one caller (HL-T12a, the third choice). First Aid's
    Injured and Serious rows and surgery's critical give their points here.

    `mend` is a door and pushes nothing (WN-T4), and the push census keeps
    one caller per door (tests/test_client_state.py, `DOOR_WRITES`): two
    rules that each called it would be two callers. It pushes nothing
    either: the rule that calls it writes after it (First Aid's mark), so
    the rule pushes, once, at its end (Character Panel CL-T1, CLD9; the
    census's `RELAYS`).

    Returns:
        int: points that landed (0 with no points, no location, or refused).
    """
    landed = 0
    if points and location is not None:
        landed = wounds.mend(patient, location, points)
    return landed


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
    # `_mend` before the mark: a location made whole is not marked
    # (`mark_tended` refuses it). The push comes after the mark, the row's
    # last write, once for every won row (CL-T1, CLD9).
    outcome["points"] = _mend(patient, location, points)
    if location is not None:
        wounds.mark_tended(patient, location)
    client_state.push(patient, "char")
    # HL6: a won test teaches; the use is never routine (+0, a bandage and
    # minutes, one won test per location until it is whole), so
    # `meaningful` stays True (TestImprovementCallSiteCensus).
    outcome["improved"] = healer.attempt_skill_improvement("first_aid", check)
    return outcome


def maimed_of(patient):
    """
    The locations surgery could take *maimed* from now (HL9, 2; Healing
    HL-T12b, the second choice): *maimed* with no clock running, in
    `body.LOCATIONS` order. `operate` with no location named takes the one,
    asks which of several, and with none says why. Only reads the patient;
    what the healer knows and carries is `surgery_refusal`'s.

    Returns:
        list of str: locations, possibly empty.
    """
    states = wounds.states_of(patient)
    clocks = wounds.clocks_of(patient)
    return [location for location in wounds.LOCATIONS
            if states.get(location) == wounds.MAIMED and location not in clocks]


def surgery_refusal(healer, patient, location, kit):
    """
    Why an operation on `location` of `patient` is refused now, or None
    (HL9, 2, 3 and 7). Asked when `operate` begins and again by `surgery`
    when its time is out (TR2). Rolls nothing and writes nothing.

    In this order: `ONESELF`, since nobody operates on themselves (HL9, 3);
    `UNTAUGHT`, a healer who does not know the healer's kit's recipe (HL3);
    `SEVERED`, which has no cure (HL9, 7); `BLEEDING`, a clock still running,
    which is First Aid's Major row first (HL9, 2); `NOT_MAIMED`; `NO_KIT`,
    no kit or one the healer does not carry; `KIT_BROKEN`. A maimed location
    with no damage -- a death empties the damage and keeps the state (WN9)
    -- is not refused.

    Args:
        healer: the character who operates.
        patient: the character operated on.
        location (str): a key of `body.LOCATIONS`.
        kit: the healer's kit, or None.

    Raises:
        ValueError: for any other `location`, before anything is asked.

    Returns:
        str or None: a reason, or None when the operation may be made.
    """
    _check(location)
    if patient is healer:
        return ONESELF
    if not skill_base.knows_healing(healer):
        return UNTAUGHT
    state = wounds.states_of(patient).get(location)
    if state == wounds.SEVERED:
        return SEVERED
    if location in wounds.clocks_of(patient):
        return BLEEDING
    if state != wounds.MAIMED:
        return NOT_MAIMED
    if kit is None or kit.location != healer:
        return NO_KIT
    if kit.is_broken:
        return KIT_BROKEN
    return None


def surgery(healer, patient, location, kit):
    """
    Make one Healing test on `location` of `patient` and do what it says
    (HL9; p. 60). What refuses is asked here, now (TR2).

    THE TEST: `healing` at +0 with the healer's `physical_modifier()` whole,
    as First Aid's (WN7's reason), and no penalty of its own; the trait is
    made here if it is missing (`skill_base.ensure_healing`, OQ-HL7).

    THE KIT is worn once as soon as the test is made, whatever it gives --
    won, lost or fumbled (HL9, 4 and 6) -- by the kit's own
    `OPERATION_WEAR`. A refused operation wears nothing.

    WHAT IT DOES: won, *maimed* is taken (`wounds.cure_maimed`), and a
    critical gives `SURGERY_CRITICAL_POINTS` if the location is hurt
    (`_mend`, which pushes). Lost, nothing more: it may be made again.
    **A fumble is a lost test** (HL-T12a's STOPP 0, the fifth choice, D):
    the book's *permanently maimed* is not built (HL9, 4), and neither is
    the lock's one point through the writer. The operated location stands
    at a Major Wound nearly always -- its clock stopped, its damage still
    there -- and a point through the writer with no `made` gives what a
    Major Wound gives whatever the test (Wounds WN-T8, choice B): the clock
    again, and on a vital location the body out with 52.5 seconds. Surgery
    is never dangerous, only dear (HL9, 4), and the point was the lock's
    means where that is its reason. A won test teaches (HL6), `meaningful`
    left True: a kit's wear and minutes, never routine.

    Args:
        healer: the character who operates.
        patient: the character operated on; never the healer.
        location (str): a key of `body.LOCATIONS`.
        kit: the healer's kit, carried.

    Raises:
        ValueError: for any other `location`, before anything is rolled.

    Returns:
        dict: {
            "refusal": the reason, or None,
            "result": the test's result, or None when refused,
            "points": Hit Points that landed (only on a won critical),
            "improved": what `attempt_skill_improvement` returned, or None,
            "condition": the kit's condition after the wear, or None when
                refused,
        }
    """
    reason = surgery_refusal(healer, patient, location, kit)
    outcome = {"refusal": reason, "result": None, "points": 0, "improved": None,
               "condition": None}
    if reason is not None:
        return outcome
    skill_base.ensure_healing(healer)
    check = skillcheck.skill_check(skill_base.value_of(healer, SURGERY_SKILL),
                                   healer.physical_modifier())
    outcome["result"] = check["result"]
    outcome["condition"] = kit.apply_wear(kit.OPERATION_WEAR)
    won = check["success"]
    if not won:   # lost or fumbled: the time and the kit's wear (choice D)
        return outcome
    wounds.cure_maimed(patient, location)
    critical = check["result"] == skillcheck.CRITICAL
    outcome["points"] = _mend(patient, location,
                              SURGERY_CRITICAL_POINTS if critical else 0)
    client_state.push(patient, "char")   # after the last write (CL-T1)
    outcome["improved"] = healer.attempt_skill_improvement("healing", check)
    return outcome

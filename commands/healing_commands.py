"""
Healing commands: `treat`, with `tend` (Healing Decomposition §10, Task
HL-T10; Combat Design §4.4, HL4, HL5, HL8, HL12; TR2, TR3, TR5), and
`operate` (§11, Task HL-T12b; HL9, HL12, HL13).

The command around the rule (§2, the fourth choice). `world/treatment.py`
says which row a location is on, what refuses it, what the test is and what
each outcome does; this module finds the patient, picks the location, holds
the material, takes the time and says what happens. It decides nothing the
rule decides.

THE FORM (choice 2)
- `treat <someone> [<location>]`, `treat me [<location>]`; `tend` is the
  same. The patient is found by `names.find_other` (MLD11; Close Combat
  ML-T16) -- `me` and `self`, then NM's search over the room without the
  healer, TR5's first sentence, then the room -- and kept as an object
  (TR2).
- The location is read from the END of the arguments, since a short
  description has several words: the last two or the last one, matched
  against the seven names with a space or an underscore (`left arm`,
  `left_arm`, `head`). A word is taken only when something stands before it;
  `treat left arm` asks whom. A bare `arm` or `leg` asks which.
- With no location, `treatment.most_urgent` picks; when it finds none, the
  unconsciousness (`row_for(patient, None)`). A body hurt only where the
  rule refuses is told why for its most damaged location, so a marked arm
  is not "nothing to treat" (HL12).

AT THE START, in this order: the search and the room (`find_other`; the
room read when the treatment begins as well as when it acts, ML17); not a
character (a creature has its own line, OQ-HL4); a statue (§4.2); the row
or its refusal; the material, a `bandage` before a `cloth`, carried in the
hands (`caller.contents`, as `inscribe` looks); another healer on the
location (HL4, `wounds.treated_by`); `timed_actions.start` on the HEALER
(HL8, 2); `wounds.note_treatment`; the lines. Nothing is used up here (HL5).

WHEN THE TIME IS OUT (choice 4), `_finish_treatment`: the slot is claimed
first, so a fault can never leave the healer busy; the patient is read
again -- there, in the healer's room, no statue (a death moves the body to
its respawn); the material is looked for again; the rule is called, which
reads the row itself (TR2). A refusal then is a refusal: nothing is used.
Otherwise the material is deleted, won or lost (HL5), and the outcome's
lines follow. The location chosen at the start is kept; its row is not.

THE LOG (HL-T11; HL13): one `treat` line in the activity log for every
treatment whose test is made, written in `_finish` after the material is
deleted and before the outcome's lines, so a fault in a line never loses
the event. The actor is the healer; `counterpart` the patient's pair (the
healer's own for oneself, since then the two are one); `skill`, the row
that applied when the time was out (TR2), the test's result and the
material. A treatment that never reaches its test -- the healer gone, the
patient gone, the material gone, the rule refusing then -- writes nothing.

THE PUSHES (choice 6): none here. The material's deletion pushes the
holder's `char` (`ObjectParent.at_object_delete`), the rule pushes the
patient's after a won row, and a fumble's point goes through the writer.

THE LINES (choices 3 and 5, HL12): no figures. A line to one reader goes
through `msg`, with another named by `get_display_name(reader)`; the room's
through `msg_contents` with `$You()` and role keys (TR3), and it names no
location: what a bystander sees is ML's. A location is *the left arm* to
another's healer and *your left arm* on oneself. A critical has the won
line: the difference is a figure. OQ-HL6: the test is made when the time is
out, so a critical does not halve the time (Combat Design §5).

OPERATE (HL-T12b), built around `treatment.surgery` as `treat` is around
`first_aid`, and written beside it with its own text, so that no older
mutant's `old` is repeated (tools/mutants/hl_t10.toml, hl_t11.toml):
- The form: `operate <someone> [<location>]`, read by `parse_target`, with
  its own *on whom*; the patient found as `treat` finds it (`find_other`). With no location, `treatment.maimed_of`: one is taken,
  several are asked about (nothing is urgent, and each try costs the kit),
  none is told why for its most telling location -- maimed and bleeding,
  then severed -- through the rule, or that there is nothing there.
- The kit (`find_kit`): carried, by typeclass (the prototype has no tag), the
  first whole one, else the first spent one so that the rule says it is
  spent. Looked for again when the time is out and handed to the rule, which
  asks everything again (TR2); a refusal then wears nothing and writes
  nothing. A kit this operation spends still gives it, and is said.
- The time: `OPERATE_DICE` x `OPERATE_SECONDS`, rolled at the start, in the
  healer's slot only (HL9, 5; HL8, 2). No note on the patient: the note is
  HL4's, for a clock's alarm, and surgery holds no clock. A second surgeon
  on the same location is refused at the end, by `not_maimed`, at no cost.
- The log: one `treat` line per operation whose test is made, `skill`
  `healing`, `row` `maimed` (the state operated on), `material`
  `healers_kit` -- its own `record(`, one call per command (HL13).
- The lines: the healer's names the location and its state in words, the
  room's names none; a fumble is a lost test (HL-T12a, D) and has the lost
  lines. No push here: the rule pushes after a won operation's last write
  (Character Panel CL-T1), and a kit's condition is not in the snapshot.
"""

from random import randint

from django.conf import settings
from evennia.utils import logger
from evennia.utils.utils import inherits_from

from commands.command import Command
from world import (
    activity_log, fatigue, names, skillcheck, timed_actions, treatment, wounds)

# HL5: 1D3 real minutes, rolled when the treatment begins (calibration).
TREAT_SECONDS = 60
TREAT_DICE = 3

# The material, in the order it is looked for (HL5): a bandage, else cloth
# at CLOTH_PENALTY. Matched by tag, as the crafting contrib and `inscribe`
# match theirs.
BANDAGE = "bandage"
CLOTH = "cloth"
MATERIALS = (BANDAGE, CLOTH)
MATERIAL_CATEGORY = "crafting_material"

CREATURE_TYPECLASS = "typeclasses.creatures.Creature"

LIMBS = ("right_arm", "left_arm", "right_leg", "left_leg")
SIDELESS = ("arm", "leg")

# The player's words for a location (WN-T11's names, `wounds.report`).
WORDS = {}
for _key in wounds.LOCATIONS:
    WORDS[_key] = _key
    WORDS[_key.replace("_", " ")] = _key
del _key

# --- Refusals (choice 3) -----------------------------------------------------
WHOM = "Treat whom?"
WHICH = "Which {limb}, left or right?"
NOT_A_BODY = "You cannot treat {target}."
CREATURE = "You know how to tend people, not beasts."
STONE = "Nothing you can do will mend stone."
NOTHING_THERE = "There is nothing there for you to tend."
NOTHING_ON_YOU = "You have nothing to tend."
NO_MATERIAL = "You have no bandage, nor any cloth to tear for one."
ALREADY = "{other} is already tending {whose} {where}."
REFUSALS = {
    treatment.UNHURT: "{Whose} {where} is not hurt.",
    treatment.TENDED: (
        "{Whose} {where} has been tended already; it needs time now, "
        "not another bandage."
    ),
    treatment.MAIMED: "{Whose} {where} is maimed; that is past bandages, and wants a surgeon.",
    treatment.STARVING: (
        "Hunger and thirst have hold of {body}; no bandage mends it until it is "
        "fed and watered."
    ),
}

# --- The beginning (choice 5) ------------------------------------------------
WITH = {BANDAGE: "with a bandage", CLOTH: "with strips torn from your cloth"}
BEGIN_OTHER = "You kneel beside {patient} and "
BEGIN_SELF = "You "
BEGIN = {
    treatment.INJURED: "begin to bind {whose} hurt {where}, {material}.",
    treatment.SERIOUS: (
        "begin to bind {whose} {where}'s " + wounds.LEVEL_WORDS[wounds.SERIOUS]
        + ", {material}."
    ),
    treatment.MAJOR: (
        "press hard on {whose} {where}, which is " + wounds.BLEEDING + ", {material}."
    ),
}
BEGIN_ROUSE = "You kneel and try to rouse {patient}."
BEGIN_PATIENT = "{healer} kneels beside you and begins to tend your {where}."
BEGIN_ROOM = "$You(healer) kneels beside $you(patient) and sets to work."
BEGIN_ROOM_SELF = "$You(healer) sits down to tend a wound."

# --- The end (choices 4 and 5) -----------------------------------------------
INTERRUPTED = "You leave off tending the wound."
GONE = "Your patient is no longer here; the work comes to nothing."
NOTHING_LEFT = "You reach for something to bind it with, and have nothing."
BROKEN = "Something went wrong as you finished your work."

WON = {
    treatment.INJURED: "You tie off the {used} on {whose} {where}; it will mend the better for it.",
    treatment.SERIOUS: "You bind {whose} {where}'s wound closed.",
    treatment.MAJOR: "The bleeding from {whose} {where} slows, and stops.",
    treatment.UNCONSCIOUS: "You have done what you can.",
}
WON_LIMB = "You bind {whose} {where}'s wound closed; it will bear use again."
LOST = "You do what you can for {whose} {where}, but it does no good; the {used} is spent."
LOST_ROUSE = "You do what you can to rouse {patient}, but it does no good; the {used} is spent."
FUMBLED = "Your hands slip, and you make {whose} {where} worse."

WON_PATIENT = {
    treatment.INJURED: "{healer} finishes binding your {where}.",
    treatment.SERIOUS: "{healer} finishes binding your {where}.",
    treatment.MAJOR: "{healer} stops the bleeding from your {where}.",
}
LOST_PATIENT = "{healer} finishes with your {where}, but it does no good."
FUMBLED_PATIENT = "{healer} fumbles, and your {where} hurts worse."
END_ROOM = "$You(healer) finishes tending $you(patient)."
END_ROOM_SELF = "$You(healer) finishes tending a wound."

# --- operate (Healing HL-T12b) -----------------------------------------------
# HL9 (5): 1D3 x 10 game minutes -- 150, 300 or 450 real seconds (calibration).
OPERATE_SECONDS = 150
OPERATE_DICE = 3

# The kit, found by its typeclass: its prototype carries no tag.
KIT_TYPECLASS = "typeclasses.healers_kit.HealersKit"
# The log's `material` (HL13): the kit's prototype key.
KIT_MATERIAL = "healers_kit"

OPERATE_WHOM = "Operate on whom?"
OPERATE_WHICH = "Which: {choices}?"
OPERATE_NOT_A_BODY = "You cannot operate on {target}."
OPERATE_NOTHING = "There is nothing there for a surgeon."
OPERATE_REFUSALS = {
    treatment.ONESELF: (
        "You cannot cut and stitch your own body; another must do it for you."
    ),
    treatment.UNTAUGHT: "You do not know the healer's art well enough to operate.",
    treatment.SEVERED: "The {where} is gone; no surgeon can give it back.",
    treatment.BLEEDING: (
        "The {where} is still bleeding; it must be bound before a surgeon can "
        "work on it."
    ),
    treatment.NOT_MAIMED: "The {where} is not maimed; there is nothing there for a surgeon.",
    treatment.NO_KIT: "You have no healer's kit.",
    treatment.KIT_BROKEN: "Your healer's kit is spent; you need another.",
}

OPERATE_BEGIN = (
    "You kneel beside {patient}, open your healer's kit and begin work on the "
    "maimed {where}."
)
OPERATE_BEGIN_PATIENT = (
    "{healer} kneels beside you, opens a healer's kit and begins work on your {where}."
)
OPERATE_BEGIN_ROOM = "$You(healer) kneels beside $you(patient) and opens a healer's kit."
OPERATE_INTERRUPTED = "You leave off your work and close the kit."
OPERATE_GONE = "Your patient is no longer here; you put the kit away."
OPERATE_WON_LIMB = "You close the last stitch; the {where} will bear use again."
OPERATE_WON = "You close the last stitch in the {where}; the worst of it is mended."
OPERATE_WON_PATIENT = "{healer} finishes work on your {where}; it feels whole again."
OPERATE_LOST = "You work long over the {where}, but cannot set it right."
OPERATE_LOST_PATIENT = "{healer} finishes work on your {where}, but it is no better."
OPERATE_END_ROOM = "$You(healer) closes the healer's kit beside $you(patient)."
KIT_SPENT = "Your healer's kit is spent."


def parse_target(args):
    """
    Split `treat`'s arguments into who and where (choice 2).

    Returns:
        tuple: (target text, location key or None, a line to send instead
            or None).
    """
    words = args.split()
    if len(words) >= 2:
        two = " ".join(words[-2:]).lower()
        if two in WORDS:
            rest = " ".join(words[:-2])
            return rest, WORDS[two], None if rest else WHOM
        one = words[-1].lower()
        if one in WORDS:
            return " ".join(words[:-1]), WORDS[one], None
        if one in SIDELESS:
            return "", None, WHICH.format(limb=one)
    return " ".join(words), None, None


def find_material(char):
    """
    The material `char` holds, a bandage before cloth (HL5), or None.

    Returns:
        tuple or None: (the object, BANDAGE or CLOTH).
    """
    for tag in MATERIALS:
        for obj in char.contents:
            if obj.tags.has(tag, category=MATERIAL_CATEGORY):
                return obj, tag
    return None


def _where(location):
    return location.replace("_", " ")


def _whose(healer, patient, capital=False):
    word = "your" if healer is patient else "the"
    return word.capitalize() if capital else word


def refusal_line(healer, patient, location, reason):
    """The line for one of the rule's reasons (choice 3); no figures."""
    if location is None:   # only UNHURT has no location
        return NOTHING_ON_YOU if healer is patient else NOTHING_THERE
    return REFUSALS[reason].format(
        Whose=_whose(healer, patient, capital=True),
        where=_where(location),
        body="your body" if healer is patient else "that body",
    )


def why_not(patient):
    """
    Why a body with nothing `most_urgent` would take is refused (choice 2):
    the reason for its most damaged location, ties in `body.LOCATIONS`
    order, or the unconsciousness's answer when no location is hurt.

    Returns:
        tuple: (location or None, reason).
    """
    damages = wounds.damage_of(patient)
    worst = None
    for location in wounds.LOCATIONS:
        if damages.get(location, 0) > 0 and (
                worst is None or damages[location] > damages[worst]):
            worst = location
    if worst is None:
        return None, treatment.UNHURT
    return worst, treatment.row_for(patient, worst)[1]


def _say_room(healer, patient, line, line_self):
    room = healer.location
    if room is None:
        return
    if healer is patient:
        room.msg_contents(line_self, from_obj=healer, mapping={"healer": healer},
                          exclude=[healer])
    else:
        room.msg_contents(line, from_obj=healer,
                          mapping={"healer": healer, "patient": patient},
                          exclude=[healer, patient])


def _tell_patient(healer, patient, line, location):
    """A line to the patient, unless she is the healer or senseless."""
    if healer is patient or wounds.unconscious(patient):
        return
    patient.msg(line.format(healer=names.line_start(healer, patient),
                            where=_where(location)))


def _tell_outcome(healer, patient, location, outcome, used):
    """The outcome's lines (choice 5): the row that applied at the end."""
    row, result = outcome["row"], outcome["result"]
    words = {"whose": _whose(healer, patient), "used": used,
             "patient": patient.get_display_name(healer)}
    if location is not None:
        words["where"] = _where(location)
    if result in (skillcheck.CRITICAL, skillcheck.SUCCESS):
        line = WON[row]
        if row == treatment.SERIOUS and location in LIMBS:
            line = WON_LIMB
        healer.msg(line.format(**words))
        if row in WON_PATIENT:
            _tell_patient(healer, patient, WON_PATIENT[row], location)
    elif result == skillcheck.FUMBLE and location is not None:
        healer.msg(FUMBLED.format(**words))
        _tell_patient(healer, patient, FUMBLED_PATIENT, location)
    elif location is None:
        healer.msg(LOST_ROUSE.format(**words))
    else:
        healer.msg(LOST.format(**words))
        _tell_patient(healer, patient, LOST_PATIENT, location)
    _say_room(healer, patient, END_ROOM, END_ROOM_SELF)


def _begin(healer, patient, location, row, held):
    """The three lines when the work begins (choice 5)."""
    name = patient.get_display_name(healer)
    if row == treatment.UNCONSCIOUS:
        healer.msg(BEGIN_ROUSE.format(patient=name))
    else:
        lead = BEGIN_SELF if healer is patient else BEGIN_OTHER.format(patient=name)
        healer.msg(lead + BEGIN[row].format(whose=_whose(healer, patient),
                                            where=_where(location),
                                            material=WITH[held]))
        _tell_patient(healer, patient, BEGIN_PATIENT, location)
    _say_room(healer, patient, BEGIN_ROOM, BEGIN_ROOM_SELF)


class CmdTreat(Command):
    """
    Tend a wound, another's or your own.

    Usage:
      treat <someone> [<location>]
      treat me [<location>]
      tend <someone> [<location>]

    Kneel and bind a wound with a bandage, or with strips torn from a bolt of
    cloth, which serves worse. It takes a minute or three; only you are kept
    busy, and if you move or |wstop|n, or your patient leaves, the work comes
    to nothing and nothing is used. When it is done the bandage is spent,
    whether or not it helped.

    Name a location -- head, chest, abdomen, left arm, right arm, left leg,
    right leg -- or leave it out, and you take the worst: a wound bleeding
    out, then a serious wound, then the most hurt. A body knocked senseless
    with nothing else to treat you try to rouse.

    A location you have bound well needs time, not another bandage, until it
    is whole. Bandages give nothing to a starving or thirsting body, and a
    maimed limb wants a surgeon. Treating yourself is harder.

    Examples:
      treat youth
      treat youth left arm
      tend me
    """

    key = "treat"
    aliases = ["tend"]
    locks = "cmd:all()"
    help_category = "Survival"

    def func(self):
        caller = self.caller
        if caller.refuse_if_collapsed(fatigue.CANNOT_HANDLE):
            return
        text, location, line = parse_target(self.args)
        if line is None and not text:
            line = WHOM
        if line is not None:
            caller.msg(line)
            return
        patient = names.find_other(caller, text)
        if not patient:
            return   # find_other() has told the caller
        if not inherits_from(patient, settings.BASE_CHARACTER_TYPECLASS):
            if inherits_from(patient, CREATURE_TYPECLASS):
                caller.msg(CREATURE)
            else:
                caller.msg(NOT_A_BODY.format(target=patient.get_display_name(caller)))
            return
        if patient.is_statue:
            caller.msg(STONE)
            return

        if location is None:
            location = treatment.most_urgent(patient)
        row, reason = treatment.row_for(patient, location)
        if location is None and reason is not None:
            location, reason = why_not(patient)
        if reason is not None:
            caller.msg(refusal_line(caller, patient, location, reason))
            return

        found = find_material(caller)
        if found is None:
            caller.msg(NO_MATERIAL)
            return
        _material, held = found

        if location is not None:
            other = wounds.treated_by(patient, location)
            if other is not None and other is not caller:
                caller.msg(ALREADY.format(other=names.line_start(other, caller),
                                          whose=_whose(caller, patient),
                                          where=_where(location)))
                return

        seconds = randint(1, TREAT_DICE) * TREAT_SECONDS
        marker = timed_actions.start(
            caller, "treat", seconds, _finish_treatment, patient, location,
            label="treating", interrupt_msg=INTERRUPTED,
        )
        if marker is None:
            return   # busy or senseless: start() has told the caller
        if location is not None and not wounds.note_treatment(patient, location, caller, marker):
            # Not reached: `treated_by` was asked in this same tick. Kept so
            # that a note refused never leaves a treatment that holds nothing.
            timed_actions.claim(caller, marker)
            return

        _begin(caller, patient, location, row, held)


def _finish_treatment(healer, patient, location, marker):
    """
    The time is out (choice 4). Runs as the delay's callback, outside the
    command handler, so a fault is logged and the healer told by hand; the
    slot is empty before anything else, so a fault never leaves the healer
    busy. A stale marker, a healer who moved or logged out: silent, as the
    interruption has already spoken.
    """
    if not timed_actions.claim(healer, marker):
        return
    try:
        _finish(healer, patient, location)
    except Exception:
        logger.log_trace("treat: the end of a treatment raised.")
        healer.msg(BROKEN)


def _finish(healer, patient, location):
    """Everything read again, the rule called, the material used (HL5, TR2)."""
    if (not patient.pk or patient.location is None
            or patient.location != healer.location or patient.is_statue):
        healer.msg(GONE)
        return
    found = find_material(healer)
    if found is None:
        healer.msg(NOTHING_LEFT)
        return
    material, used = found
    outcome = treatment.first_aid(healer, patient, location, cloth=used == CLOTH)
    if outcome["refusal"] is not None:
        healer.msg(refusal_line(healer, patient, location, outcome["refusal"]))
        return
    material.delete()
    activity_log.record(
        "treat", healer,
        counterpart=[patient.dbref, patient.key],
        skill=treatment.SKILL,
        row=outcome["row"],
        result=outcome["result"],
        material=used,
    )
    _tell_outcome(healer, patient, location, outcome, used)
    text = healer._improvement_feedback(outcome["improved"])
    if text:
        healer.msg(text)


# --- operate (Healing HL-T12b) -----------------------------------------------

def find_kit(char):
    """
    The healer's kit `char` carries (the third choice): the first whole one,
    else the first spent one, so that the rule refuses it as spent and not
    as missing; None when none is carried.
    """
    spent = None
    for obj in char.contents:
        if inherits_from(obj, KIT_TYPECLASS):
            if not obj.is_broken:
                return obj
            if spent is None:
                spent = obj
    return spent


def operate_refusal_line(location, reason):
    """The line for one of surgery's reasons (the fourth choice); no figures."""
    return OPERATE_REFUSALS[reason].format(where=_where(location))


def _no_body_to_operate_on(caller, patient):
    """The line refusing what is no body to operate on, or None."""
    if not inherits_from(patient, settings.BASE_CHARACTER_TYPECLASS):
        if inherits_from(patient, CREATURE_TYPECLASS):
            return CREATURE
        return OPERATE_NOT_A_BODY.format(target=patient.get_display_name(caller))
    if patient.is_statue:
        return STONE
    return None


def _why_no_operation(patient):
    """
    The most telling location of a body with nothing `maimed_of` would take
    (the second choice): a maimed location still bleeding, then a severed
    one, in `body.LOCATIONS` order; None when there is neither.
    """
    states = wounds.states_of(patient)
    clocks = wounds.clocks_of(patient)
    for wanted in (wounds.MAIMED, wounds.SEVERED):
        for location in wounds.LOCATIONS:
            if states.get(location) == wanted and (
                    wanted == wounds.SEVERED or location in clocks):
                return location
    return None


def _either(locations):
    """`the head, the right arm or the left leg`."""
    named = [f"the {_where(location)}" for location in locations]
    return ", ".join(named[:-1]) + " or " + named[-1]


def _tell_operation(healer, patient, location, outcome):
    """The outcome's lines (the seventh choice); a fumble is a lost test."""
    where = _where(location)
    if outcome["result"] in (skillcheck.CRITICAL, skillcheck.SUCCESS):
        line = OPERATE_WON_LIMB if location in LIMBS else OPERATE_WON
        healer.msg(line.format(where=where))
        _tell_patient(healer, patient, OPERATE_WON_PATIENT, location)
    else:
        healer.msg(OPERATE_LOST.format(where=where))
        _tell_patient(healer, patient, OPERATE_LOST_PATIENT, location)
    _say_room(healer, patient, OPERATE_END_ROOM, OPERATE_END_ROOM)


class CmdOperate(Command):
    """
    Operate on a maimed limb or body, to take the maiming away.

    Usage:
      operate <someone> [<location>]

    A maimed location keeps its use from the body however well it heals.
    Someone who knows the healer's art, and carries a healer's kit, can
    kneel and work on it for a few minutes, and only you are kept busy.
    If you move or |wstop|n, or your patient leaves, the work comes to
    nothing and the kit is not worn. When it is done the kit is worn,
    whether or not the work took.

    Name a location -- head, chest, abdomen, left arm, right arm, left leg,
    right leg -- or leave it out when only one is maimed. A wound still
    bleeding must be stopped first, with `treat`. Nobody can operate on
    themselves, and a severed limb is past any surgeon.

    Examples:
      operate youth
      operate youth left arm
    """

    key = "operate"
    locks = "cmd:all()"
    help_category = "Survival"

    def func(self):
        caller = self.caller
        if caller.refuse_if_collapsed(fatigue.CANNOT_HANDLE):
            return
        text, location, line = parse_target(self.args)
        if line == WHOM or (line is None and not text):
            line = OPERATE_WHOM
        if line is not None:
            caller.msg(line)
            return
        patient = names.find_other(caller, text)
        if not patient:
            return   # find_other() has told the caller
        line = _no_body_to_operate_on(caller, patient)
        if line is not None:
            caller.msg(line)
            return

        if location is None:
            choices = treatment.maimed_of(patient)
            if len(choices) > 1:
                caller.msg(OPERATE_WHICH.format(choices=_either(choices)))
                return
            location = choices[0] if choices else _why_no_operation(patient)
            if location is None:
                caller.msg(OPERATE_NOTHING)
                return

        reason = treatment.surgery_refusal(caller, patient, location, find_kit(caller))
        if reason is not None:
            caller.msg(operate_refusal_line(location, reason))
            return

        seconds = randint(1, OPERATE_DICE) * OPERATE_SECONDS
        marker = timed_actions.start(
            caller, "operate", seconds, _finish_operation, patient, location,
            label="operating", interrupt_msg=OPERATE_INTERRUPTED,
        )
        if marker is None:
            return   # busy or senseless: start() has told the caller

        caller.msg(OPERATE_BEGIN.format(patient=patient.get_display_name(caller),
                                        where=_where(location)))
        _tell_patient(caller, patient, OPERATE_BEGIN_PATIENT, location)
        _say_room(caller, patient, OPERATE_BEGIN_ROOM, OPERATE_BEGIN_ROOM)


def _finish_operation(healer, patient, location, marker):
    """
    The time is out. The delay's callback, as `_finish_treatment` is: the
    slot is claimed first, so a fault never leaves the healer busy, and a
    fault is logged and the healer told. A stale marker is silent.
    """
    if not timed_actions.claim(healer, marker):
        return
    try:
        _end_operation(healer, patient, location)
    except Exception:
        logger.log_trace("operate: the end of an operation raised.")
        healer.msg(BROKEN)


def _end_operation(healer, patient, location):
    """Everything read again, the kit found again, the rule called (TR2)."""
    there = (patient.pk and patient.location is not None
             and patient.location == healer.location and not patient.is_statue)
    if not there:
        healer.msg(OPERATE_GONE)
        return
    outcome = treatment.surgery(healer, patient, location, find_kit(healer))
    if outcome["refusal"] is not None:
        healer.msg(operate_refusal_line(location, outcome["refusal"]))
        return
    activity_log.record(
        "treat", healer,
        counterpart=[patient.dbref, patient.key],
        skill=treatment.SURGERY_SKILL,
        row=wounds.MAIMED,
        result=outcome["result"],
        material=KIT_MATERIAL,
    )
    _tell_operation(healer, patient, location, outcome)
    if outcome["condition"] is not None and outcome["condition"] <= 0:
        healer.msg(KIT_SPENT)
    text = healer._improvement_feedback(outcome["improved"])
    if text:
        healer.msg(text)

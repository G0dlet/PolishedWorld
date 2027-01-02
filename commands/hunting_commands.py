"""
commands/hunting_commands.py
============================

Player command for hunting passive creatures.

Hunting is resolved as a single Mongoose Legend OPPOSED skill test -- the
hunter's Hunting skill against the creature's flee_skill -- not as combat rounds.
A creature that fights back is no quarry: `hunt` refuses it (`NO_QUARRY`, DR8
(5)), and `attack` and `shoot` begin that fight (world/fight.py). A win routes
through Creature.at_death(), which leaves the corpse that `harvest` works on.
"""

from random import choice

from evennia.prototypes.spawner import spawn
from evennia.utils import logger

from commands.command import Command
from typeclasses.characters import capital
from world.skillcheck import (
    opposed_check, skill_check, ATTACKER, DEFENDER, CRITICAL, FUMBLE,
)
from world.harvest_templates import get_template, get_part, compute_yield
from world import activity_log
from world import decay
from world import creature_wounds
from world import fatigue
from world import fight
from world import haven

HUNT_COOLDOWN = 30      # real seconds between hunt attempts, per character
HARVEST_COOLDOWN = 30   # real seconds between harvest attempts, per character
HARVEST_TOOL_BONUS = 10  # circumstance bonus when a knife is carried (no penalty if absent)

# What `hunt` says of a species that fights (Dangerous Rooms DR-T11; DR8 (5),
# DRD7 (4)): why, and no command. `{name}` is the creature as the hunter reads
# it in a sentence, with its capital.
NO_QUARRY = "{name} is no quarry. It would turn on you."

# What `hunt` says of a quarry that lies senseless or dying (Hunt
# Reconciliation HR-T1; HRD4 (1), (3), OQ-HR2): why there was no chase, in a
# line of its own before `at_death`'s *You fell*. `{name}` as in NO_QUARRY.
HELPLESS_QUARRY = "{name} lies senseless and cannot run. There is nothing to stalk."

# Known by its path, as the corpse knows the coin pile: no import of the class.
_FOOD = "typeclasses.consumables.Food"


class CmdHunt(Command):
    """
    Hunt a wild creature for meat and materials.

    Usage:
        hunt <creature>

    Pits your Hunting skill against the animal's wariness. Success brings
    it down; a clean escape sends it bolting from the area; sometimes
    neither of you gains the upper hand and you can try again. An animal
    that lies senseless or dying cannot run, and is simply taken. A beast
    that would turn on you is no quarry: that is a fight.

    |whunt|n knows nothing of a sling. For an animal quick to dodge it is
    the surer way; see |whelp shoot|n.

    Hunting is tiring -- you can only attempt it every half-minute or so.
    """

    # What each of `hunt` and `shoot` rolls against, in each one's help (Hunt
    # Reconciliation HR-T3; HRD5): Hunting against `flee_skill`, which the
    # help calls wariness, and no figure printed. No alias: `stalk` will be
    # how a hunter comes near (Hunting D3, TP6), which `HELPLESS_QUARRY`'s
    # *nothing to stalk* already says, so it does not fell an animal today
    # (OQ-HR3, HR-T3's STOPP 0).
    key = "hunt"
    aliases = []
    locks = "cmd:all()"
    help_category = "Survival"

    def func(self):
        caller = self.caller

        # 0. The body's own bars, first, before anything is read (HB2, ML14;
        #    Close Combat ML-T23): a collapsed or senseless body, then a
        #    running Major Wound's clock. A refusal costs nothing.
        if caller.refuse_if_collapsed(fatigue.CANNOT_MOVE):
            return
        if caller.refuse_if_out_of_the_fight():
            return

        # 1. Per-character real-time rate limit.
        if not caller.cooldowns.ready("hunt"):
            left = caller.cooldowns.time_left("hunt", use_int=True)
            caller.msg(
                f"You are still recovering from the chase. "
                f"Wait {left}s before hunting again."
            )
            return

        # 2. Need a target name.
        target_name = self.args.strip()
        if not target_name:
            caller.msg("Hunt what?")
            return

        # 3. Resolve the target among huntable creatures in the room.
        creatures = [
            o for o in caller.location.contents
            if o.is_typeclass("typeclasses.creatures.Creature", exact=False)
        ]
        if not creatures:
            caller.msg("There is nothing here to hunt.")
            return
        target = caller.search(target_name, candidates=creatures)
        if not target:
            return  # search() already messaged the caller (no-match / multimatch)

        # 3b. The attack guard (Haven HV-T5; PV3, HV6): no hunt in a haven,
        #     the hunter's room or the quarry's. Asked after the cooldown and
        #     the search and before the claim, so a refusal costs nothing: no
        #     claim, no roll, no cooldown.
        refusal = haven.attack_refusal(caller, target)
        if refusal:
            caller.msg(refusal)
            return

        # 3c. Quarry is a creature with no temper (Dangerous Rooms DR-T11;
        #     DR8 (5)). Asked after the guard, so a haven speaks first, and
        #     before the claim, so the refusal costs nothing either.
        if target.has_temper():
            caller.msg(NO_QUARRY.format(name=capital(target.name_in_sentence(caller))))
            return

        # 4. Race guard: claim the creature for this hunt. ndb is per-process and
        #    set+checked synchronously within this single reactor tick, so two
        #    hunters cannot both pass this gate for the same creature. The
        #    Creature.at_death() pk-check is a second line of defence.
        if target.ndb.hunted_by is not None and target.ndb.hunted_by is not caller:
            caller.msg(
                f"Someone else is already hunting {target.get_display_name(caller)}."
            )
            return
        target.ndb.hunted_by = caller

        try:
            # 4b. A helpless quarry is taken with no roll (Hunt Reconciliation
            #     HR-T1; HRD4 (1), (3)): one that lies senseless or dying
            #     (OUT or DYING), as a blow at it is a critical with no roll
            #     (HB1). After the guard, the temper and the claim, so a haven
            #     still speaks first and two hunters cannot take one animal.
            #     The cooldown is set as for any resolved hunt; no roll is no
            #     test, so nothing trains. A quarry hurt and on its feet
            #     (HURT, BADLY_HURT, STANDING) goes on to the test unmodified
            #     (HRD4 (2); core p. 145).
            if target.is_helpless():
                caller.cooldowns.add("hunt", HUNT_COOLDOWN)
                caller.msg(HELPLESS_QUARRY.format(
                    name=capital(target.name_in_sentence(caller))))
                target.at_death(caller, how=creature_wounds.HOW_HUNT)
                return

            # 5. Resolve the opposed Legend skill test.
            hunting = caller.skills.get("hunting")
            hunting_value = hunting.value if hunting else 0  # counter .value = current + mod
            flee = target.db.flee_skill or 0

            # The hunter's physical modifier (overload W3.1, fatigue S3.2); the
            # quarry's side is unmodified.
            result = opposed_check(
                hunting_value, flee, attacker_mod=caller.physical_modifier()
            )
            winner = result["winner"]

            # 6. The attempt happened -> commit the cooldown for every resolved
            #    outcome (win / flee / stalemate). Bailouts above (no target,
            #    bad name, on cooldown) never reach here, so they are free.
            caller.cooldowns.add("hunt", HUNT_COOLDOWN)

            if winner == ATTACKER:
                # On-use skill improvement (Component B.3). A won hunt trains
                # "hunting". opposed_check returns stalemate unless a side
                # succeeds, so an ATTACKER win always carries a successful
                # attacker roll -> pass that side's own skill_check dict.
                # No difficulty datum comparable to `min_skill` here (flee_skill
                # is the quarry's opposing roll, not a level the hunt is written
                # for); meaningful=True is deliberate (Skill Progression decomp
                # section 7 E.3, Trivial Work TD5), not an omission.
                imp = caller.attempt_skill_improvement("hunting", result["attacker"])
                # Caught. at_death() does its own kill messaging, spawns the
                # corpse (from H3.2), and deletes the creature.
                target.at_death(caller, how=creature_wounds.HOW_HUNT)
                # C.1 tick-feedback AFTER the kill line: "you catch it" -> "you
                # got better at hunting".
                text = caller._improvement_feedback(imp)
                if text:
                    caller.msg(text)
                return

            if winner == DEFENDER:
                # Clean escape -> the animal flees the area.
                self._flee(caller, target)
                return

            # STALEMATE: inconclusive. A hunter fumble gets a mishap flavour but
            # is still no-kill/no-flee, matching the rulebook's "re-roll later".
            if result["attacker"]["result"] == FUMBLE:
                caller.msg(
                    "You stumble at the worst moment and lose your line on it. "
                    "You can try again."
                )
            else:
                caller.msg(
                    "You can't get a clean shot; the quarry keeps its distance. "
                    "You can try again."
                )
        finally:
            # Release the claim if the creature still exists. A kill deletes it
            # (pk becomes None), taking its ndb with it, so only clear when live.
            if target.pk:
                target.ndb.hunted_by = None

    @staticmethod
    def _flee(caller, creature):
        """
        Send a creature bolting out of the room on a clean escape.

        Prefers moving it through a random traversable exit so it stays in the
        world (the spawn cap then self-heals naturally via CreatureSpawnScript).
        Despawns it only when the room has no exit to flee through. A lame
        creature does not leave the room by itself (DR11 (3), DR-T23), and
        one that lies on the ground does not walk out (DR10 (4)): it breaks
        away and stays, and is never despawned.

        The walk is a traverse through the chosen exit, with its hooks and
        without its announcements, as `creature_turn._flee` walks (Hunt
        Reconciliation HR-T2; HRD7, OQ-HR1): both rooms push their panels,
        `Creature.at_post_move` sets the walk home and the room reached looks
        about. `Creature.at_pre_move` gives each attacker of the quarry its
        free exchange (SR3), and a blow that fells or kills it calls the walk
        off, its own lines having said so; the hunt's lines are said only
        once the walk is made.
        """
        name = capital(creature.name_in_sentence(caller))
        if creature_wounds.is_lame(creature) or fight.lies(creature):
            caller.msg(f"{name} breaks away from you, but it cannot run.")
            caller.location.msg_contents(
                f"{name} breaks away, but it cannot run.", exclude=caller
            )
            return

        exits = [ex for ex in creature.location.exits if ex.access(creature, "traverse")]
        if not exits:
            caller.msg(f"{name} breaks away and bolts before you can close in.")
            caller.location.msg_contents(
                f"{name} bolts away, startled.", exclude=caller
            )
            creature.delete()
            return

        exit_ = choice(exits)
        if creature.move_to(exit_.destination, quiet=True, move_type="traverse",
                            exit_obj=exit_):
            caller.msg(f"{name} breaks away and bolts before you can close in.")
            caller.location.msg_contents(
                f"{name} bolts away, startled.", exclude=caller
            )


class CmdHarvest(Command):
    """
    Harvest usable parts from a creature corpse.

    Usage:
        harvest <part> from <corpse>
        harvest <corpse>

    The second form lists what a corpse still has to offer. Each part takes a
    skill check -- a clean success yields it, a botch ruins it, and a near miss
    lets you try again. Soft parts (meat, hide) spoil as the corpse decays, so
    don't dawdle. A knife in hand makes the work a little easier.

    A person's remains are not quarry: what they carried is taken back with
    get, not harvest.

    You can harvest once every half-minute or so.
    """

    key = "harvest"
    aliases = ["skin", "butcher"]
    locks = "cmd:all()"
    help_category = "Survival"

    def func(self):
        caller = self.caller
        if caller.refuse_if_collapsed(fatigue.CANNOT_HANDLE):
            return

        # 1. Per-character real-time rate limit.
        if not caller.cooldowns.ready("harvest"):
            left = caller.cooldowns.time_left("harvest", use_int=True)
            caller.msg(
                f"Your hands are still unsteady from the last effort. "
                f"Wait {left}s before harvesting again."
            )
            return

        # 2. Parse "<part> from <corpse>" vs a bare "<corpse>" (inspection).
        args = self.args.strip()
        if " from " in args:
            lhs, _, rhs = args.partition(" from ")
            part_name = lhs.strip().lower() or None
            corpse_name = rhs.strip()
        else:
            part_name = None
            corpse_name = args  # may be "" -> auto-pick a lone corpse

        # 3. Resolve the corpse (messages + returns None on miss/ambiguity).
        corpse = self._find_corpse(caller, corpse_name)
        if not corpse:
            return

        # 4. Lazy expiry: a fully-spent corpse crumbles instead of being
        #    harvested. `is_expired` decides; `Corpse.crumble()` -- the single
        #    writer for expiry -- leaves the contents in the room, deletes the
        #    body, and says so to the room (the harvester included).
        if corpse.is_expired:
            corpse.crumble()
            return

        # 4b. A person's remains are not quarry. PlayerCorpse inherits Corpse's
        #     creature_type default ("rabbit") and every player corpse stores it,
        #     so the template lookups below would read it. Refuse on the flag,
        #     not on that data. After step 4, so an expired body still crumbles
        #     here; before steps 5-6, so neither the listing nor a named part
        #     ever reaches a template. A free bailout, like a bad part name.
        if corpse.db.is_player_corpse:
            # The word to type, so the key: since Names K3 (NM-T11) a body's
            # key is `corpse` and names nobody, and its display name (*the
            # body of ...*) is not something the search takes.
            caller.msg(
                f"That is no quarry, but what remains of someone. "
                f"To take something back: get <item> from {corpse.key}."
            )
            return

        # 5. No part named -> just show what's available and stop (free action).
        if not part_name:
            self._show_parts(caller, corpse)
            return

        # 6. Validate the part against this corpse's template. Typo/unknown part
        #    is a free bailout (no cooldown), like hunt's bad-name path.
        part = get_part(corpse.db.creature_type, part_name)
        if not part:
            valid = ", ".join(get_template(corpse.db.creature_type) or [])
            corpse_label = corpse.get_display_name(caller)
            if valid:
                caller.msg(
                    f"You can't harvest '{part_name}' from {corpse_label}. "
                    f"You could take: {valid}."
                )
            else:
                caller.msg(f"There is nothing worth harvesting on {corpse_label}.")
            return

        corpse_label = corpse.get_display_name(caller)

        # 7. Already taken (or ruined) -> nothing to attempt, free bailout.
        if part_name in corpse.db.harvested:
            caller.msg(f"The {part_name} has already been taken from {corpse_label}.")
            return

        # 8. Decay gate: soft parts pass only while the corpse is fresh enough.
        #    Blocked by world-state, not by the player's effort -> free bailout.
        #    Meat passes while the body is no worse than stale, under 48 hours,
        #    and is born as old as the body (step 10), so it is never born off:
        #    raw meat is off from 48 (Food Decomposition FOD3).
        if corpse.decay_stage > part["max_stage"]:
            caller.msg(
                f"The {part_name} of {corpse_label} is too far gone to be worth taking."
            )
            return

        # 9. Resolve the Mongoose Legend skill check for this part.
        trait = caller.skills.get(part["skill"])
        skill_value = trait.value if trait else 0   # counter .value = current + mod
        modifier = (
            part["difficulty"] + self._tool_modifier(caller) + caller.physical_modifier()
        )
        outcome = skill_check(skill_value, modifier)
        result = outcome["result"]

        # On-use skill improvement (Component B.3). Trains the part's own skill
        # (usually "hunting"); the per-skill improve cooldown means a harvest
        # moments after the hunt is naturally throttled -- no double-dip.
        # No difficulty datum comparable to `min_skill` here (part["difficulty"]
        # is Legend's situational roll modifier, not a level the part is written
        # for); meaningful=True is deliberate (Skill Progression decomp section
        # 7 E.3, Trivial Work TD5), not an omission.
        imp = caller.attempt_skill_improvement(part["skill"], outcome)

        # 10. Apply the outcome.
        if outcome["success"]:
            is_crit = result == CRITICAL
            qty = compute_yield(part, corpse.db.creature_siz, critical=is_crit)

            # Claim the slot BEFORE spawning so a spawn failure can be refunded
            # cleanly and a retry can't double-dip. Single-threaded reactor makes
            # this atomic against any concurrent harvest.
            corpse.db.harvested[part_name] = True
            spawned = []
            try:
                # The body's age, read once: every food cut from it is born
                # this old (FOD3; Cooking E3), before the move to the hands,
                # so that move settles it at its first place. A hide or a bone
                # is no food and gets no record. A fault here takes the spawn's
                # road below: the claim refunded, the partial spawn binned.
                age = corpse.age_hours
                for _ in range(qty):
                    spawned.append(spawn(part["prototype"])[0])
                for obj in spawned:
                    if obj.is_typeclass(_FOOD, exact=False):
                        decay.start(obj, used=age)
            except Exception:
                # Refund the claim and bin any partial spawns. Technical failure
                # -> no cooldown penalty (mirrors CmdForage's spawn-fail path).
                del corpse.db.harvested[part_name]
                for obj in spawned:
                    obj.delete()
                logger.log_trace()
                caller.msg("Something goes wrong and you come away empty-handed.")
                return

            # Into the hands, or at the feet past the ceiling (W5.1): the count
            # below stays true, and the set-down line says how many did not
            # stay in hand.
            set_down = caller.receive_or_set_down(spawned)

            if is_crit:
                caller.msg(
                    f"|gWith rare skill|n you take {qty} {part_name} from {corpse_label}."
                )
            else:
                caller.msg(f"You harvest {qty} {part_name} from {corpse_label}.")
            if set_down:
                caller.msg(caller.set_down_message(set_down))
            caller.location.msg_contents(
                f"$You() harvests {part_name} from {corpse_label}.",
                from_obj=caller,
                exclude=caller,
            )

        elif result == FUMBLE:
            # Botched: the part is ruined, the slot spent.
            corpse.db.harvested[part_name] = True
            caller.msg(f"|rYou botch the work|n and ruin the {part_name} on {corpse_label}.")
            caller.location.msg_contents(
                f"$You() botches the harvest, ruining part of {corpse_label}.",
                from_obj=caller,
                exclude=caller,
            )

        else:
            # Plain failure: no yield, part untouched -> retryable.
            caller.msg(
                f"You can't cleanly take the {part_name} from {corpse_label}. "
                f"You can try again."
            )
        
        # C.1 tick-feedback after the harvest outcome line.
        text = caller._improvement_feedback(imp)
        if text:
            caller.msg(text)

        # 11. An attempt resolved (success/fumble/failure) -> commit the cooldown.
        #     Every earlier `return` is a free bailout that never reaches here.
        caller.cooldowns.add("harvest", HARVEST_COOLDOWN)

        # Launch Minimum L2.2: one line when the attempt spent the part -- a
        # clean take (the yield) or a botch (the part ruined, nothing taken).
        # A plain failure changed nothing and can be retried, so it is not an
        # event. After the cooldown, the attempt's last write; the outcome
        # lines went first because they sit inside the branches above.
        if outcome["success"] or result == FUMBLE:
            activity_log.record(
                "gather",
                caller,
                command="harvest",
                node=corpse.key,
                prototype=part["prototype"],
                part=part_name,
                yields=[obj.key for obj in spawned] if outcome["success"] else [],
                success=bool(outcome["success"]),
            )

    # ------------------------------------------------------------------ helpers

    @staticmethod
    def _find_corpse(caller, name):
        """Resolve a Corpse in the room: named search, lone auto-pick, or prompt."""
        corpses = [
            o for o in caller.location.contents
            if o.is_typeclass("typeclasses.corpse.Corpse", exact=False)
        ]
        if not corpses:
            caller.msg("There is no corpse here to harvest.")
            return None
        if name:
            return caller.search(name, candidates=corpses)  # messages on miss
        if len(corpses) == 1:
            return corpses[0]
        names = ", ".join(c.get_display_name(caller) for c in corpses)
        caller.msg(f"Harvest from which corpse? You see: {names}.")
        return None

    @staticmethod
    def _show_parts(caller, corpse):
        """List the corpse's parts with per-part status (available/taken/decayed)."""
        template = get_template(corpse.db.creature_type)
        label = corpse.get_display_name(caller)
        if not template:
            caller.msg(f"There is nothing worth harvesting on {label}.")
            return
        stage = corpse.decay_stage
        lines = []
        for part_name, part in template.items():
            if part_name in corpse.db.harvested:
                status = "already taken"
            elif stage > part["max_stage"]:
                status = "too decayed"
            else:
                status = "available"
            lines.append(f"  {part_name} ({status})")
        caller.msg(
            f"{label} looks {corpse.decay_stage_name}. You could harvest:\n"
            + "\n".join(lines)
        )

    @staticmethod
    def _tool_modifier(caller):
        """+bonus if a knife is carried; no penalty when absent.

        Unlike crafting (which penalises improvised tools), bare-handed
        field-dressing is normal here -- a knife only helps. This keeps a
        knifeless new player from being locked out of the survival payoff.
        """
        for obj in caller.contents:
            if obj.tags.has("knife", category="crafting_tool"):
                return HARVEST_TOOL_BONUS
        return 0

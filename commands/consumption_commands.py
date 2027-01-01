"""
Consumption commands: eat and drink.

These apply gauge restoration that items only describe (see
typeclasses/consumables.py): Food -> hunger, Drink -> thirst. Restoration
auto-clamps to the gauge max via the trait setter, so no manual upper bound
is needed. Condition buffs (starving/dehydrated) are cleared by the survival
ticker on its next pass once the gauge is back above zero.
"""

import inspect
import re

from django.conf import settings
from evennia.utils.utils import inherits_from
from commands.command import Command
from world import timed_actions
from world import activity_log
from world import client_state
from world import fatigue
from world import names
from world import sleep
from world import sleep_help
from world import water
from world import wounds
from typeclasses.consumables import Drink, Food, WaterVessel

# What `eat` says of a food's stage (Food Decomposition §3, FOD4): after the
# food's own line for a turning one, and in its place for one that is off.
TURNING_LINE = "It has begun to turn, and sits badly."
OFF_LINE = "It stinks. You would be sick."

# `wake <name>` (Sleep and Bedroll NI-T5, NID4): one line to the room, read by
# each from their own side, and a reason for each who is not woken, to the one
# who typed alone.
SHAKEN = "$You(waker) $conj(shake) $you(sleeper) awake."
NOT_A_SLEEPER = "You cannot wake {target}."
STONE = "Stone does not wake."
SENSELESS = "{Target} lies senseless. Shaking will not help."
NOT_YET = "You shake {target}, but {they} will not wake yet."
NOT_ASLEEP = "{Target} is already awake."


class CmdEat(Command):
    """
    Eat something to restore hunger.

    Usage:
      eat <food>

    Of several portions of one food, the oldest that is still good is
    eaten first. A portion that has begun to turn sits badly and does
    half the good. Food that has gone off is not eaten.
    """

    key = "eat"
    help_category = "survival"

    def func(self):
        caller = self.caller
        if caller.refuse_if_collapsed(fatigue.CANNOT_HANDLE):   # S3.4
            return
        query = self.args.strip()
        if not query:
            caller.msg("Eat what?")
            return

        obj = self._choose(query)
        if not obj:
            return  # nothing left to eat, and the caller has been told

        if not inherits_from(obj, Food):
            caller.msg(f"You can't eat {obj.get_display_name(caller)}.")
            return

        if not obj.pk:
            return  # already consumed (defensive; see notes)

        # The food is read before the gauge (OQ-FO4, Adam, 2026-12-21): what
        # is wrong with the thing is said even to a full eater.
        stage = obj.stage
        if stage == Food.OFF:
            caller.msg(OFF_LINE)
            return

        # Survival Loop S1.2b (OQ-S6, lock G1): food is not eaten into a full
        # gauge -- it would be deleted for nothing.
        hunger = caller.traits.hunger
        if hunger.current >= hunger.max:
            caller.msg("You aren't hungry.")
            return

        # Turning gives half, rounded down (FOD4; Cooking CP14).
        restore = obj.restore_amount if stage == Food.FRESH else obj.restore_amount // 2
        item_key = obj.key  # read before delete(), for the event line
        hunger_before = caller.traits.hunger.current
        caller.traits.hunger.current += restore  # auto-clamps to max
        caller.msg(obj.consume_message.format(key=obj.get_display_name(caller)))
        if stage == Food.TURNING:
            caller.msg(TURNING_LINE)
        caller.location.msg_contents(
            f"$You() eats {obj.key}.", from_obj=caller, exclude=caller
        )
        obj.delete()
        # Launch Minimum L2.2: after the last write (the food deleted). The
        # field is `verb`, not `kind`: `kind` is reserved by record(). `delta`
        # is what the gauge actually gained, after the trait's own clamp;
        # `stage` is the stage the food was eaten at (FO-T5).
        activity_log.record(
            "consume",
            caller,
            verb="eat",
            item=item_key,
            gauge="hunger",
            stage=Food.STAGE_NAMES[stage],
            delta=caller.traits.hunger.current - hunger_before,
        )
        # W4.2: hunger moved, and the food left `carried`.
        client_state.push(caller, "survival", "char")

    def _choose(self, query):
        """
        The one thing `eat` is about, or None when the caller has been told
        why there is none (FOD4).

        The search is asked quietly. No match, or a match of unlike things,
        is asked again aloud, so the caller gets the game's own line and
        list, as before. When every match is a `Food` of one key, the
        portions are read: those past their end are ended, with one line,
        and the oldest that is not off is chosen -- or an off one, which the
        caller refuses. The pack commands take one of identical things by
        searching stacked (`commands/inventory_commands.py`); `eat` cannot,
        since its portions are alike in name and unlike in age.
        """
        caller = self.caller
        found = caller.search(query, quiet=True)
        if not found:
            caller.search(query)
            return None
        if len(found) > 1 and not (
            all(inherits_from(obj, Food) for obj in found)
            and len({obj.key for obj in found}) == 1
        ):
            caller.search(query)
            return None
        foods = [obj for obj in found if inherits_from(obj, Food) and obj.pk]
        ended = [obj for obj in foods if obj.is_expired]
        if ended:
            self._end(ended)
        if len(found) == 1:
            return None if ended else found[0]
        left = [obj for obj in foods if obj.pk]
        if not left:
            return None
        good = [obj for obj in left if obj.stage != Food.OFF]
        if not good:
            return left[0]
        return max(good, key=lambda obj: obj.age_hours)

    def _end(self, foods):
        """
        End the portions past their end that `eat` read, with one line for
        them all (OQ-FO4 (b)): each is ended quietly (`crumble(tell=False)`),
        since a bearer told by each would hear the line once a portion
        (FO-T6 STOPP 0, point 2).
        """
        name = foods[0].get_display_name(self.caller)
        for food in foods:
            food.crumble(tell=False)
        self.caller.msg(Food.END_LINE.format(name=name))


class CmdDrink(Command):
    """
    Drink to restore thirst.

    Usage:
      drink
      drink <source>
      drink <container>

    With no argument you drink at a spring or other water source here,
    from cupped hands. Name a container you carry, a waterskin for
    instance, to drink from it instead; a container is never chosen
    for you.

    A bucket can be drunk from too, but most of what you tip out is
    spilled.
    """

    key = "drink"
    help_category = "survival"

    def func(self):
        caller = self.caller
        if caller.refuse_if_collapsed(fatigue.CANNOT_HANDLE):   # S3.4
            return
        query = self.args.strip()
        if not query:
            # Survival Loop SL2: bare `drink` means the source, never a
            # carried vessel -- its charges are the player's to spend.
            source = water.source_in(caller.location)
            if source is None:
                caller.msg(water.salt_line(caller.location) or "Drink from what?")
                return
            self._drink_from_source(source)
            return

        # A word for the sea is answered with the salt only where it finds
        # nothing else: `water` also finds a carried waterskin (FID5). Every
        # other word goes straight to the search below.
        if query.lower() in water.SEA_WORDS:
            salt = water.salt_line(caller.location)
            if salt and not caller.search(query, quiet=True):
                caller.msg(salt)
                return

        obj = caller.search(query)
        if not obj:
            return

        if water.is_source(obj):
            self._drink_from_source(obj)
            return

        if not inherits_from(obj, WaterVessel):
            caller.msg(f"You can't drink from {obj.get_display_name(caller)}.")
            return

        if not obj.pk:
            return

        if obj.is_empty():
            caller.msg(f"The {obj.get_display_name(caller)} is empty.")
            return

        # Survival Loop S1.2b (OQ-S6, lock F1): as at the source, a draught is
        # not spent into a full gauge.
        thirst = caller.traits.thirst
        if thirst.current >= thirst.max:
            caller.msg("You aren't thirsty.")
            return

        thirst_before = caller.traits.thirst.current
        # A draught from a vessel not made to be drunk from is worth the same
        # as a default skin's, and spills others with it (VSD2, amended).
        made_for_it = inherits_from(obj, Drink)
        worth = obj.restore_amount if made_for_it else water.DRAUGHT
        caller.traits.thirst.current += worth  # auto-clamps to max
        spilled = obj.take_draught()
        # Launch Minimum L2.2: after the last write, before the first message.
        activity_log.record(
            "consume",
            caller,
            verb="drink",
            item=obj.key,
            gauge="thirst",
            delta=caller.traits.thirst.current - thirst_before,
            charges_left=obj.charges,
        )
        name = obj.get_display_name(caller)
        if made_for_it:
            caller.msg(obj.consume_message.format(key=name))
        else:
            line = f"You tip the {name} and drink."
            if spilled:
                share = "Most" if spilled > 1 else "Half"
                line += (
                    f" {share} of it goes down your front. Pour it into "
                    "something smaller and you would lose none."
                )
            caller.msg(line)
        if obj.is_empty():
            caller.msg(f"The {name} runs dry.")
        client_state.push(caller, "survival")   # W4.2

    def _drink_from_source(self, source):
        """
        Drink at a water source: three draughts at once, free (SL2).

        A character already at full thirst is told so and nothing is written:
        the source costs nothing, so a line with no gain would only be noise
        in the activity log (S1.1 lock C1). The line has no `charges_left`,
        because a source has none.

        Args:
            source (ResourceNode): A water source in the caller's room.
        """
        caller = self.caller
        thirst = caller.traits.thirst
        if thirst.current >= thirst.max:
            caller.msg("You aren't thirsty.")
            return

        thirst_before = thirst.current
        caller.traits.thirst.current += water.SOURCE_RESTORE  # auto-clamps to max
        # Launch Minimum L2.2: after the last write, before the first message.
        activity_log.record(
            "consume",
            caller,
            verb="drink",
            item=source.key,
            gauge="thirst",
            delta=caller.traits.thirst.current - thirst_before,
        )
        caller.msg(
            f"You kneel at the {source.get_display_name(caller)} and drink from "
            "cupped hands. The water is cold enough to ache."
        )
        caller.location.msg_contents(
            f"$You() kneels at the {source.get_display_name()} and drinks.",
            from_obj=caller,
            exclude=caller,
        )
        client_state.push(caller, "survival")


class CmdEmpty(Command):
    """
    Empty a container.

    Usage:
      empty <container>

    Pour out what a container you carry holds, so it can be filled
    with something else. Emptying does not wear it.
    """

    key = "empty"
    help_category = "survival"

    def func(self):
        caller = self.caller
        if caller.refuse_if_collapsed(fatigue.CANNOT_HANDLE):   # S3.4
            return
        query = self.args.strip()
        if not query:
            caller.msg("Empty what?")
            return

        obj = caller.search(query, candidates=caller.contents)
        if not obj:
            return

        name = obj.get_display_name(caller)
        if not inherits_from(obj, WaterVessel) or not obj.refillable:
            caller.msg(f"You can't empty the {name}.")
            return
        if obj.is_empty():
            caller.msg(f"The {name} is already empty.")
            return

        # Survival Loop SL3 / S1.2 lock D: no wear, no log line (water from
        # a source is free), no push (no panel shows what a vessel holds).
        obj.pour_out()
        caller.msg(f"You upend the {name} and let it run out.")
        caller.location.msg_contents(
            f"$You() upends the {obj.get_display_name()} and lets it run out.",
            from_obj=caller,
            exclude=caller,
        )


class CmdPour(Command):
    """
    Pour water from one container into another.

    Usage:
      pour <container> into <container>

    Pours as much as the second has room for, or all the first holds.
    You must carry both. Water of another kind is not mixed: empty the
    container first.

    The container you fill wears as it does at a source. The one you pour
    from does not.
    """

    key = "pour"
    help_category = "survival"

    # "<from> into <to>"; `in` is read too, as `put` has it. Either side may
    # be missing, and func() asks for what is.
    _WORDS = re.compile(r"^(?P<source>.*?)\b(?:into|in)\b(?P<target>.*)$", re.IGNORECASE)

    def func(self):
        caller = self.caller
        if caller.refuse_if_collapsed(fatigue.CANNOT_HANDLE):
            return
        words = self._WORDS.match(self.args.strip())
        source_name = (words["source"] if words else self.args).strip()
        target_name = words["target"].strip() if words else ""
        if not source_name:
            caller.msg("Pour what into what?")
            return

        source = caller.search(source_name, candidates=caller.contents)
        if not source:
            return
        source_shown = source.get_display_name(caller)
        if not self._is_vessel(source):
            caller.msg(f"You can't pour from the {source_shown}.")
            return
        if not target_name:
            caller.msg(f"Pour the {source_shown} into what? To pour it out, use 'empty'.")
            return

        target = caller.search(target_name, candidates=caller.contents)
        if not target:
            return
        target_shown = target.get_display_name(caller)
        if not self._is_vessel(target):
            caller.msg(f"You can't pour water into the {target_shown}.")
            return
        if target is source:
            caller.msg(f"You can't pour the {source_shown} into itself.")
            return
        if source.is_empty():
            caller.msg(f"The {source_shown} is empty.")
            return
        held = target.held_kind()
        if held is not None and held != source.held_kind():
            caller.msg(f"The {target_shown} holds {water.kind_word(held)}. Empty it first.")
            return
        if target.room_left() <= 0:
            caller.msg(f"The {target_shown} is already full.")
            return

        # A spent vessel gives out when it is filled again, as at a source,
        # and before anything moves: the last fill was still drunk (VSD6).
        if target.is_broken:
            caller.msg(
                f"The worn {target_shown} splits apart as you pour, ruined beyond use. "
                f"The water stays in the {source_shown}."
            )
            caller.location.msg_contents(
                f"$Your() worn {target.get_display_name()} splits apart.",
                from_obj=caller,
                exclude=caller,
            )
            target.delete()
            return

        # No line in the activity log and no push, as `empty`: water from a
        # source is free, and no panel shows what a vessel holds.
        source.pour_into(target)
        line = f"You pour from the {source_shown} into the {target_shown}"
        line += " until it is full." if target.room_left() <= 0 else "."
        if source.is_empty():
            line += f" The {source_shown} runs dry."
        caller.msg(line)
        caller.location.msg_contents(
            f"$You() pours from the {source.get_display_name()} into the "
            f"{target.get_display_name()}.",
            from_obj=caller,
            exclude=caller,
        )

    @staticmethod
    def _is_vessel(obj):
        return inherits_from(obj, WaterVessel) and obj.refillable


class CmdRest(Command):
    """
    Sit down and rest.

    Usage:
      rest

    Rest takes the worst of the weariness off you, slowly and anywhere. The
    last of it only sleep will take: see |whelp sleep|n. Use 'rest' again,
    |wstop|n, or move, to end it.

    Crafting, working and resting each take time, and you can only be
    doing one of them at once.
    """

    key = "rest"
    help_category = "survival"

    def func(self):
        """
        Toggle resting.

        `rest` occupies the shared timed-action slot (Epic A), so this asks the
        slot what is going on and branches on WHICH action holds it:

        - a rest: toggle it off (`stop_resting`).
        - anything else: fall through to `start_resting()`, whose `start()`
          refuses with "You are already <label>." (D3, T2). The other action
          is NOT interrupted -- `rest` during a chore is answered, not used as
          a way to cancel the chore.
        - nothing: start resting.

        The branch reads the record's `key`, not its `label`: the label is
        player-facing wording and free to change; the key is the identity.

        A body that sleeps, has fallen or lies senseless is refused before the
        slot is asked (NI-T6).
        """
        caller = self.caller
        if caller.refuse_if_collapsed(sleep.FELL):
            return
        record = timed_actions.is_busy(caller)
        if record is not None and record.key == "rest":
            caller.stop_resting()
            return
        caller.start_resting()


class CmdSleep(Command):
    """
    Lie down and sleep.

    Usage:
      sleep
    """

    key = "sleep"
    help_category = "survival"

    def get_help(self, caller, cmdset):
        """
        How it is typed, and then the topic's text (`world/sleep_help.py`).
        Evennia lets a command's help go before a topic of the same name, so
        the topic is called `fatigue` and its text is read from here as well.
        An alias of this command would be a word that lies down when typed.
        """
        return f"{inspect.cleandoc(self.__doc__)}\n\n{sleep_help.help_text()}"

    def func(self):
        """`world.sleep` does all of it."""
        sleep.lie_down(self.caller)


class CmdWake(Command):
    """
    Wake up, or wake another.

    Usage:
      wake
      wake <someone>

    Ends your sleep, or that of someone here. What was slept is not lost.
    """

    key = "wake"
    help_category = "survival"

    def func(self):
        """
        End the caller's own sleep, or that of the one who is named, found as
        `treat` finds a patient (TR5; `names.find_other`).

        A sleeper does not wake another, nor itself by a name mistyped. What
        keeps the one named from waking is asked the gravest first, by readers
        that wake no one, and told to the caller alone.
        """
        caller = self.caller
        text = self.args.strip()
        if not text:
            sleep.get_up(caller)
            return
        if caller.refuse_if_collapsed(fatigue.CANNOT_WAKE, sleeper_may=True):
            return
        target = names.find_other(caller, text)
        if not target:
            return   # find_other() has told the caller
        if target is caller:
            sleep.get_up(caller)
            return
        if sleep.is_asleep(caller):
            caller.msg(sleep.ASLEEP)
            return
        if not inherits_from(target, settings.BASE_CHARACTER_TYPECLASS):
            named = getattr(target, "name_in_sentence", target.get_display_name)
            caller.msg(NOT_A_SLEEPER.format(target=named(caller)))
            return
        if target.is_statue:
            caller.msg(STONE)
            return
        name = target.name_in_sentence(caller)
        if wounds.lies_senseless(target):
            caller.msg(SENSELESS.format(Target=names.line_start(target, caller)))
        elif target.db.collapsed:
            caller.msg(NOT_YET.format(target=name, they=names.pronoun(target, "you")))
        elif not sleep.rouse(target):
            caller.msg(NOT_ASLEEP.format(Target=names.line_start(target, caller)))
        else:
            caller.location.msg_contents(
                SHAKEN, from_obj=caller,
                mapping={"waker": names.InSentence(caller),
                         "sleeper": names.InSentence(target)})

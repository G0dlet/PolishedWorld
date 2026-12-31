"""
The fire's commands (Food Decomposition FO-T10; FOD6): `build fire` and `feed
fire`. The fire itself, its numbers and its readings are `typeclasses/fire.py`.

Both act at once, with no timed act (FO-T10 STOPP 0, point 6): what is asked
for and what is spent are then one step on the reactor, so two who build in
one room cannot both make a fire. Neither rolls a skill (CQ7). Both take only
wood that is carried loose, as `craft` does, not what lies in a sack; and
only what bears the tag `wood`, which nothing made of wood does.
"""

from evennia import create_object
from evennia.utils import logger

from commands.command import Command
from typeclasses import fire as fires
from typeclasses import shelter
from world import activity_log, fatigue, thermal


def _carried(caller, tag):
    """What `caller` carries, not in a container, that is the material `tag`."""
    return [
        obj for obj in caller.contents
        if obj.tags.has(tag, category="crafting_material")
    ]


class CmdBuildFire(Command):
    """
    Build a fire where you stand.

    Usage:
      build fire

    It takes two lengths of wood, which are spent, and a flint, which is
    not. A room holds one fire. One that has gone cold is lit again the same
    way, with two new lengths of wood.

    While it burns, it keeps the cold off everyone in the room. A fire burns
    down on its own. Look at it to see how it stands, and use feed fire to
    keep it going. Under open sky no fire can be lit in rain or snow, and
    rain or snow puts out one that burns and takes all the wood that is on
    it, so do not lay on more than you need. Under a roof the weather does
    not reach it.

    Beside a lean-to or a pitched tent a fire can be lit in rain and snow and
    burns through them, for as long as the shelter stands. It takes nobody's
    place there.
    """

    key = "build fire"
    locks = "cmd:all()"
    help_category = "Survival"

    def func(self):
        caller = self.caller
        if caller.refuse_if_collapsed(fatigue.CANNOT_HANDLE):
            return
        if self.args.strip():
            caller.msg("Type |wbuild fire|n on its own.")
            return
        room = caller.location
        if room is None:
            caller.msg("There is nowhere here to build a fire.")
            return
        shelter.end_fallen(room)    # one past its life keeps no rain off
        fire = fires.fire_in(room)
        if fire and fire.is_lit:
            caller.msg("A fire already burns here. You can feed it.")
            return
        wet = fires.wet_over_fire(room)
        if wet:
            caller.msg(f"The wood will not catch in this {'snow' if wet == 'snowing' else 'rain'}.")
            return
        if not _carried(caller, "flint"):
            caller.msg("You need a flint to light a fire with.")
            return
        wood = _carried(caller, "wood")[:fires.BUILD_WOOD]
        if len(wood) < fires.BUILD_WOOD:
            has = "only one" if wood else "none"
            caller.msg(f"You need two lengths of wood to build a fire, and you carry {has}.")
            return

        # The fire first and the wood after: a fault in the making costs
        # nothing.
        relit = fire is not None
        try:
            if not relit:
                fire = create_object(fires.Fire, key="fire", location=room)
            fire.kindle()
        except Exception:
            logger.log_trace("build fire: no fire was made")
            caller.msg("The wood will not catch.")
            return
        consumed = [length.key for length in wood]
        for length in wood:
            length.delete()
        activity_log.record(
            "craft",
            caller,
            recipe="fire",
            consumed=consumed,
            product=[fire.key],
            quality=None,
            tier=None,
            duration=None,
        )
        laid = "$conj(lay) new wood on the cold ash" if relit else "$conj(build) a fire"
        room.msg_contents(
            f"$You() {laid} and $conj(strike) a flint until it catches.",
            from_obj=caller,
        )
        thermal.apply_to_room(room)


class CmdFeedFire(Command):
    """
    Lay a length of wood on the fire here.

    Usage:
      feed fire

    Each length keeps the fire burning longer, up to what it can hold; one
    it has no room for yet is not spent. A fire that has gone out cannot be
    fed: use build fire to light it again.
    """

    key = "feed fire"
    locks = "cmd:all()"
    help_category = "Survival"

    def func(self):
        caller = self.caller
        if caller.refuse_if_collapsed(fatigue.CANNOT_HANDLE):
            return
        if self.args.strip():
            caller.msg("Type |wfeed fire|n on its own. It adds one length of wood each time.")
            return
        room = caller.location
        if room:
            shelter.end_fallen(room)    # or the wood would go out with the fire
        fire = fires.fire_in(room) if room else None
        if fire is None:
            caller.msg("There is no fire here.")
            return
        if not fire.is_lit:
            caller.msg("The fire here is cold. Build it again to light it.")
            return
        wood = _carried(caller, "wood")
        if not wood:
            caller.msg("You have no wood to feed it with.")
            return
        if not fire.feed():
            caller.msg("The fire has all the wood it can take for now.")
            return
        item = wood[0].key
        wood[0].delete()
        activity_log.record("consume", caller, verb="feed", item=item)
        room.msg_contents("$You() $conj(lay) a length of wood on the fire.", from_obj=caller)

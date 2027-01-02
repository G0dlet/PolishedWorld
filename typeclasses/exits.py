"""
Exits

Exits are connectors between Rooms. An exit always has a destination property
set and has a single command defined on itself with the same name as its key,
for allowing Characters to traverse the exit to its destination.

"""

from evennia.objects.objects import DefaultExit

from world import sleep, wounds

from .objects import ObjectParent


class Exit(ObjectParent, DefaultExit):
    """
    Exits are connectors between rooms. Exits are normal Objects except
    they defines the `destination` property and overrides some hooks
    and methods to represent the exits.

    See mygame/typeclasses/objects.py for a list of
    properties and methods available on all Objects child classes like this.

    """

    def at_failed_traverse(self, traversing_object, **kwargs):
        """
        Say nothing to a collapsed body (Survival Loop S3.4, lock B1), to a
        sleeper (Sleep and Bedroll NI-T6), to one a wound has knocked out
        (Wounds WN-T9), or to one that lies on the ground (DR10 (4);
        Dangerous Rooms DR-T20).

        `Character.at_pre_move` refused its walk and already said why (*Your
        legs will not carry you.*, *You are asleep. wake gets you up.*,
        *You lie senseless where you fell.*,
        *You are still on the ground.*);
        Evennia's *You cannot go there.* after it would be a second, wrong
        reason. Every other failure keeps it. A body no longer standing by
        the exit -- a free exchange killed it, and its death moved or
        deleted it (SR3, Close Combat ML-T24) -- is asked first and told
        nothing: its death has spoken.
        """
        if not traversing_object.pk or traversing_object.location != self.location:
            return
        if traversing_object.attributes.get("collapsed") or sleep.is_asleep(traversing_object):
            return
        if wounds.unconscious(traversing_object):
            return
        # At the call: `world.fight` imports `world.names`, which imports the
        # characters' module, which imports this one.
        from world import fight

        if fight.lies(traversing_object):
            return
        super().at_failed_traverse(traversing_object, **kwargs)

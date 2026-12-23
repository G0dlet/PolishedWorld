"""
Containers that hold ENC, not a count of things (Weight and Encumbrance, W4.1).

The containers contrib (`evennia.contrib.game_systems.containers`) supplies the
typeclass, the `get_from` lock and the two hooks; this module changes only what
"full" means. The contrib counts objects (`len(self.contents) >= capacity`);
here `capacity` is ENC, and a sack of twenty logs no longer weighs the same as
a sack of twenty sling bullets (WD5).

Rules (WD5; Weight decomposition Rev 7, W4.1 Q1-Q5):

- A container refuses an item that would take its own carried ENC above
  `capacity`. Its own ENC is the same walk the carrier's is
  (`world.encumbrance.enc_after_receiving`): the item's contents count, and
  twenty items at `enc` 0 count as 1 ENC (WD4).
- A container refuses another container, so nothing nests (one check, here).
- A container does not lighten its contents: the carrier counts them in full.

The hook runs where the contrib calls it -- `CmdPut` (`put <item> in <bag>`,
`commands/inventory_commands.py`, W4.2). A bare `move_to(container)` runs no
capacity check, as in the contrib. Each refusal says why and sets
`putter.ndb._put_refused`, so `CmdPut` drops the contrib's second line
(W4.2 Q2).

What lies in a container is where the container is, and Evennia runs no hook
on it when the container moves. `at_post_move` settles whatever in it has a
decay record (Food Decomposition FO-T7b), so a sack of meat set down in a
cellar keeps the cellar's pace, and loses it when it is carried out.
"""

from evennia.contrib.game_systems.containers.containers import ContribContainer
from evennia.utils import logger
from evennia.utils.utils import inherits_from

from world import decay, encumbrance


class Container(ContribContainer):
    """
    A container whose `capacity` is ENC (sack 10, backpack 20, saddlebag 15).

    `ObjectParent` is not listed: the contrib's base is
    `settings.BASE_OBJECT_TYPECLASS`, `typeclasses.objects.Object`, which
    already inherits it, and listing it again has no consistent MRO (Q1).

    `capacity` is the contrib's `AttributeProperty` (default 20), set per
    prototype in `world/prototypes.py`.
    """

    def at_post_move(self, source_location, move_type="move", **kwargs):
        """
        Settle what is held on the decay clock (FO-T7b): its age so far is
        booked at the old place's pace. As in `Food.at_post_move`, a fault is
        logged and never raised, since `move_to` would answer that a move
        already made had failed (objects.py:1331).
        """
        super().at_post_move(source_location, move_type=move_type, **kwargs)
        try:
            decay.settle_carried(self)
        except Exception:
            logger.log_trace(f"Container.at_post_move: decay settle failed for {self.dbref}")

    def at_pre_put_in(self, putter, target, **kwargs):
        """
        Refuse a container (Q3) or an item that would overfill this one (Q2).

        Replaces the contrib's check rather than extending it: `super()` would
        also refuse on the number of objects, which is what this class removes.
        Each refusal sets `putter.ndb._put_refused`, the flag `CmdPut` reads
        (W4.2 Q2).

        Args:
            putter (Object): who is putting `target` in.
            target (Object): what is being put in.

        Returns:
            bool: True to let `target` in.
        """
        if inherits_from(target, ContribContainer):
            putter.msg("You cannot put a container inside another.")
            putter.ndb._put_refused = True
            return False
        if encumbrance.enc_after_receiving(self, target) > self.capacity:
            putter.msg(f"The {self.key} is full.")
            putter.ndb._put_refused = True
            return False
        return True

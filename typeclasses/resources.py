"""
typeclasses/resources.py
========================

Resource nodes for player-driven gathering (foraging, water sources).

Design: lazy simulation.
    A node never runs a ticker. It stores a `last_regen` timestamp
    (absolute game-seconds, via gametime_utils) and computes how much has
    regenerated on-demand, the moment a player interacts with it. Idle
    cost is zero regardless of how many nodes exist.

    Two interaction shapes:
      * Forageable node (e.g. berry bush): finite `available`, regenerates
        one unit per `regen_interval` game-seconds up to `max_yield`.
        Harvested via the `forage` command, which spawns `yield_prototype`.
        A node may set `required_tool` to a crafting_tool tag-key (a tree
        naming "axe"); `forage` then refuses anyone not carrying a usable
        tool with that tag, and wears the tool on each successful forage.
        A node may set `yield_count`, how many units one forage takes and
        gives (a rotting log's worms); at the end, what is left of them.
        A node may set `stock_lines`, four lines for its stock from none to
        full, where the base's, a berry's words, do not suit it.
      * Water source (e.g. spring): `is_water_source=True`. Effectively
        infinite; never depletes or regenerates. Found by
        `world/water.py`, which `drink` (at the source) and `refill` (a
        refillable WaterVessel) both ask.

    A fishing ground (`FishingGround`) is a node with no `yield_prototype`:
    `forage` passes it by, and its stock is read off the water.

Persistence:
    Attributes use AttributeProperty(autocreate=False). Verified against
    evennia source: reading an unset attribute then returns the default
    WITHOUT a DB write, so read-only queries (get_available) never touch
    the DB; only state changes (harvest) persist.
"""

from evennia.typeclasses.attributes import AttributeProperty
from world.gametime_utils import get_absolute_gametime

# Assumes the standard Evennia game template typeclasses/objects.py with an
# `Object` base. If your base is named differently, adjust this import.
from typeclasses.objects import Object


class ResourceNode(Object):
    """A lazily-simulated, player-harvestable resource in the world."""

    # --- configuration (typically set per-prototype) ---
    resource_type = AttributeProperty("generic", autocreate=False)
    max_yield = AttributeProperty(5, autocreate=False)
    regen_interval = AttributeProperty(3600, autocreate=False)   # game-seconds / unit
    yield_prototype = AttributeProperty(None, autocreate=False)  # prototype spawned on harvest
    yield_count = AttributeProperty(1, autocreate=False)         # units, and objects, one forage gives
    stock_lines = AttributeProperty(None, autocreate=False)      # (none, few, some, many), or None
    is_water_source = AttributeProperty(False, autocreate=False)
    water_kind = AttributeProperty("fresh", autocreate=False)    # SL3; read on sources only
    required_tool = AttributeProperty(None, autocreate=False)    # crafting_tool tag-key, or None

    # --- mutable state ---
    available = AttributeProperty(5, autocreate=False)
    last_regen = AttributeProperty(0, autocreate=False)          # absolute game-seconds

    def at_object_creation(self):
        super().at_object_creation()
        # CRITICAL: anchor last_regen to "now" at creation. Left at the
        # default 0, a non-full node would diff against the epoch and
        # instantly appear full on its first access.
        self.last_regen = get_absolute_gametime()
        # World fixtures: a player must not be able to pick up a bush/spring.
        self.locks.add("get:false()")

    # ------------------------------------------------------------------
    # Lazy regeneration core
    # ------------------------------------------------------------------

    def _update_regen(self, now, persist=True):
        """
        Bring `available` up to date for elapsed time.

        Args:
            now (int): absolute game-seconds (from get_absolute_gametime()).
            persist (bool): if False, return the projected value WITHOUT
                writing to the DB (read-only path).

        Returns:
            int | None: projected available amount; None for water sources.
        """
        if self.is_water_source:
            return None
        avail = self.available
        if avail >= self.max_yield:
            # Full: no regen accrues. Re-anchor so a later non-full state
            # measures elapsed time from now, not from the distant past.
            if persist and self.last_regen != now:
                self.last_regen = now
            return avail
        gained = (now - self.last_regen) // self.regen_interval
        if gained <= 0:
            return avail
        new_avail = min(self.max_yield, avail + gained)
        if persist:
            self.available = new_avail
            # Advance by whole intervals only, preserving the leftover
            # fraction — otherwise partial regen progress is silently lost.
            self.last_regen = self.last_regen + gained * self.regen_interval
        return new_avail

    def get_available(self):
        """Read-only current amount (None = infinite water). No DB write."""
        if self.is_water_source:
            return None
        return self._update_regen(get_absolute_gametime(), persist=False)

    def harvest(self, quantity=1):
        """
        Take up to `quantity` units. Persists state.

        Synchronous read-modify-write: under Evennia's reactor this runs to
        completion before any other command, so two near-simultaneous
        foragers are serialised and cannot cause a lost update.

        Returns:
            int: amount actually harvested (0 if currently empty).
        """
        if self.is_water_source:
            return quantity  # infinite; refill uses WaterVessel.refill(), not this
        now = get_absolute_gametime()
        self._update_regen(now, persist=True)
        taken = min(quantity, self.available)
        if taken > 0:
            self.available -= taken
        return taken

    # ------------------------------------------------------------------
    # Player-facing appearance (read-only)
    # ------------------------------------------------------------------

    def _availability_phrase(self):
        """An immersive, number-free line about current stock.

        Deliberately vague: players read the world, not a spreadsheet.
        Uses get_available() (persist=False) — looking never writes.
        """
        if self.is_water_source:
            return "Clear water flows here, free for the taking."
        available = self.get_available()
        max_yield = self.max_yield
        resource = self.resource_type
        none, few, some, many = self.stock_lines or (
            f"It has been picked clean; no {resource} remain for now.",
            f"Only a few {resource} are left to gather.",
            f"There are some {resource} here to gather.",
            f"It is heavy with {resource}, ripe for the gathering.",
        )
        if available <= 0:
            return none
        ratio = available / max_yield if max_yield else 0
        if ratio <= 1 / 3:
            return few
        if ratio <= 2 / 3:
            return some
        return many

    def get_display_desc(self, looker, **kwargs):
        """Base description plus a live availability line. No DB write."""
        base = super().get_display_desc(looker, **kwargs)
        phrase = self._availability_phrase()
        return f"{base}\n\n{phrase}" if base else phrase


class FishingGround(ResourceNode):
    """
    A place on the shore where fish come in to feed (Fishing Decomposition
    FID6; Fishing Design FD2). A `ResourceNode` in all but its words: the
    stock, its lazy regrowth and the serialised `harvest()` are the node's,
    and everyone who fishes here shares them.

    The player's name for it is not *fishing ground*: a search matches the
    start of any word in a name, so `eat fish` would find the ground as well
    as a dried fish in the pack (FI-T10).
    """

    def _availability_phrase(self):
        """What the water shows of the stock: three steps, no number."""
        available = self.get_available()
        if available <= 0:
            return "Nothing is stirring for now. The water heaves and settles."
        if available * 2 <= self.max_yield:
            return "It is quiet. Once in a while something breaks the surface."
        return "Fish are rising: a small splash, and then another further along."

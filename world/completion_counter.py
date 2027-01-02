"""
world/completion_counter.py

How many times a character has completed each of a kind of thing, one int per
name, in one Attribute. The half that recipes and spells share, lifted out of
`RecipeMasteryHandler` (Hearth Magic MH-T3, MHD6).

    count(name)            0 if nothing is stored; a pure read
    add(name, amount=1)    the one write site; returns the new count

Two Attributes are kept this way, and each has its own caller that writes:

    recipe_mastery   `world.recipe_mastery.RecipeMasteryHandler`, which adds
                     the bonus to the roll and the registry's `all()`
    spell_mastery    this class as it is, since a spell's count gives no bonus

THE STORE
---------
* A mapping from name to count. It is tested through `collections.abc.Mapping`,
  never `isinstance(..., dict)`: Evennia hands back a `_SaverDict`, which is
  not a `dict` (verified against 6.1.0 when `skill_xp` shipped).
* The one write site copies to a plain `dict` and assigns the whole mapping
  back with `attributes.add`.
* An invalid amount raises: TypeError for a non-int (and for a bool, which
  subclasses int), ValueError for an int below 1, as in `SkillXPHandler` and
  `CurrencyHandler`. It is a bug in calling code, never a condition a player
  can be in.
* Nothing is written at creation, so the Attribute does not exist until the
  first completion, and no character needs a backfill.
* Names are taken as given, case and all: callers pass the canonical name.

Concurrency: `add()` is a read-modify-write. A character runs one timed action
at a time and Evennia's reactor is single-threaded, so two completions for one
character cannot interleave; two characters have two Attributes. Do not put a
yield, `utils.delay` or deferred between the read and the write.
"""

from collections.abc import Mapping


class CompletionCounter:
    """A per-character counter, wired onto Character as a `@lazy_property`."""

    def __init__(self, obj, db_attribute):
        """
        Args:
            obj (Object): the object whose counts these are. Duck-typed: only
                `obj.attributes` is used.
            db_attribute (str): Attribute key for the mapping.
        """
        self.obj = obj
        self._db_attribute = db_attribute

    def _store(self):
        """
        Returns:
            Mapping or None: the stored mapping (a `_SaverDict` when read back
                from the database), or None if nothing has been written.
        """
        return self.obj.attributes.get(self._db_attribute, default=None)

    def count(self, name):
        """
        Completions of one thing.

        Args:
            name (str): its canonical name.

        Returns:
            int: the stored count, or 0 if none is stored. A pure read: it
                never creates the Attribute.
        """
        store = self._store()
        if isinstance(store, Mapping):
            stored = store.get(name)
            if stored is not None:
                return int(stored)
        return 0

    @staticmethod
    def _require_positive(amount):
        """
        Reject anything that is not an int >= 1. `bool` is refused explicitly
        because it subclasses int: without that, `add(name, True)` would count
        a completion.
        """
        if isinstance(amount, bool) or not isinstance(amount, int):
            raise TypeError(f"amount must be an int, got {type(amount).__name__}: {amount!r}")
        if amount < 1:
            raise ValueError(f"amount must be at least 1, got {amount}")

    def add(self, name, amount=1):
        """
        Count completions. The only write site.

        Args:
            name (str): canonical name.
            amount (int): completions to add, >= 1.

        Returns:
            int: the new count.

        Raises:
            TypeError: `amount` is not an int, or is a bool.
            ValueError: `amount` is below 1.

        Validation runs before the read, so a rejected call leaves the store
        exactly as it was (and creates no Attribute).
        """
        self._require_positive(amount)
        store = self._store()
        updated = dict(store) if isinstance(store, Mapping) else {}
        new_count = self.count(name) + amount
        updated[name] = new_count
        self.obj.attributes.add(self._db_attribute, updated)
        return new_count

    def __repr__(self):
        store = self._store()
        stored = dict(store) if isinstance(store, Mapping) else {}
        return f"<{type(self).__name__}({self.obj}): {stored}>"

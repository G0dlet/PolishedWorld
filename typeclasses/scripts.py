"""
Scripts

Scripts are powerful jacks-of-all-trades. They have no in-game
existence and can be used to represent persistent game systems in some
circumstances. Scripts can also have a time component that allows them
to "fire" regularly or a limited number of times.

There is generally no "tree" of Scripts inheriting from each other.
Rather, each script tends to inherit from the base Script class and
just overloads its hooks to have it perform its function.

"""

from collections.abc import Mapping
from evennia.scripts.scripts import DefaultScript
from evennia.utils import gametime, logger
from evennia.prototypes.spawner import spawn
from evennia.utils.search import search_tag
from world import client_state
from world import creature_turn
from world import decay
from world import gametime_utils
from world import weather as weather_logic


class Script(DefaultScript):
    """
    This is the base TypeClass for all Scripts. Scripts describe
    all entities/systems without a physical existence in the game world
    that require database storage (like an economic system or
    combat tracker). They
    can also have a timer/ticker component.

    A script type is customized by redefining some or all of its hook
    methods and variables.

    * available properties (check docs for full listing, this could be
      outdated).

     key (string) - name of object
     name (string)- same as key
     aliases (list of strings) - aliases to the object. Will be saved
              to database as AliasDB entries but returned as strings.
     dbref (int, read-only) - unique #id-number. Also "id" can be used.
     date_created (string) - time stamp of object creation
     permissions (list of strings) - list of permission strings

     desc (string)      - optional description of script, shown in listings
     obj (Object)       - optional object that this script is connected to
                          and acts on (set automatically by obj.scripts.add())
     interval (int)     - how often script should run, in seconds. <0 turns
                          off ticker
     start_delay (bool) - if the script should start repeating right away or
                          wait self.interval seconds
     repeats (int)      - how many times the script should repeat before
                          stopping. 0 means infinite repeats
     persistent (bool)  - if script should survive a server shutdown or not
     is_active (bool)   - if script is currently running

    * Handlers

     locks - lock-handler: use locks.add() to add new lock strings
     db - attribute-handler: store/retrieve database attributes on this
                        self.db.myattr=val, val=self.db.myattr
     ndb - non-persistent attribute handler: same as db but does not
                        create a database entry when storing data

    * Helper methods

     create(key, **kwargs)
     start() - start script (this usually happens automatically at creation
               and obj.script.add() etc)
     stop()  - stop script, and delete it
     pause() - put the script on hold, until unpause() is called. If script
               is persistent, the pause state will survive a shutdown.
     unpause() - restart a previously paused script. The script will continue
                 from the paused timer (but at_start() will be called).
     time_until_next_repeat() - if a timed script (interval>0), returns time
                 until next tick

    * Hook methods (should also include self as the first argument):

     at_script_creation() - called only once, when an object of this
                            class is first created.
     is_valid() - is called to check if the script is valid to be running
                  at the current time. If is_valid() returns False, the running
                  script is stopped and removed from the game. You can use this
                  to check state changes (i.e. an script tracking some combat
                  stats at regular intervals is only valid to run while there is
                  actual combat going on).
      at_start() - Called every time the script is started, which for persistent
                  scripts is at least once every server start. Note that this is
                  unaffected by self.delay_start, which only delays the first
                  call to at_repeat().
      at_repeat() - Called every self.interval seconds. It will be called
                  immediately upon launch unless self.delay_start is True, which
                  will delay the first call of this method by self.interval
                  seconds. If self.interval==0, this method will never
                  be called.
      at_pause()
      at_stop() - Called as the script object is stopped and is about to be
                  removed from the game, e.g. because is_valid() returned False.
      at_script_delete()
      at_server_reload() - Called when server reloads. Can be used to
                  save temporary variables you want should survive a reload.
      at_server_shutdown() - called at a full server shutdown.
      at_server_start()

    """

    pass


class WeatherScript(Script):
    """
    Global weather system. Registered via settings.GLOBAL_SCRIPTS, so it
    is auto-created on first server start and re-created if ever deleted.

    State (persistent Attributes):
        db.current_weather  (str): the active global weather state.
        db.previous_weather (str): the state before the last change.
        db.decay_counters (dict): the decay clock's three counters,
            sheltered, exposed and drying, in effective game hours
            (world/decay.py, DKD2, FOD5). A script from before the third
            holds two until its next wake.
        db.decay_stamp      (int): absolute game seconds they were booked to.
        db.decay_rates     (dict): the counters' rates frozen at that stamp.

    The weather has one setter, `set_weather`; both writers (the wake and
    the admin command `weather`) use it, so the decay clock books every
    change of weather at the moment it happens.

    This is a *global* script (not attached to an object), so self.obj is
    None — we never use self.obj.msg_contents. Broadcasting is added in
    Task 1.3.
    """

    def at_script_creation(self):
        self.key = "weather"
        self.desc = "Global weather system"
        # interval / persistent / repeats come from GLOBAL_SCRIPTS settings,
        # which are authoritative; we only seed initial state here.
        if self.db.current_weather is None:
            self.db.current_weather = "clear"
            self.db.previous_weather = "clear"

    def set_weather(self, new):
        """
        The weather's one setter (DKD2): keep the old state as
        `previous_weather`, write the new one, then advance the decay clock,
        which books the span up to now at the rates frozen before the change
        and freezes the new weather's. A fault in the clock is logged and
        does not undo the write (OQ-DK1).
        """
        self.db.previous_weather = self.db.current_weather
        self.db.current_weather = new
        try:
            decay.advance(self)
        except Exception:
            logger.log_trace()

    def at_repeat(self):
        """Called every `interval` real seconds while the timer runs."""
        # The clock advances at every wake, changed weather or not, and in a
        # try of its own: a fault in it must not keep the weather from
        # turning (OQ-DK1).
        try:
            decay.advance(self)
        except Exception:
            logger.log_trace()
        # The racks are read at every wake too, before the weather turns: meat
        # that got dry since the last one is dried before a rain can count
        # against it (FO-T9). Imported here, so that this module, which Evennia
        # loads at its start, does not pull in the food and the containers.
        try:
            from typeclasses import drying_rack

            drying_rack.read_all()
        except Exception:
            logger.log_trace()
        try:
            season = gametime_utils.get_season()
            old = self.db.current_weather
            new = weather_logic.roll_weather(season, current=old)
            if new != old:
                self.set_weather(new)
                weather_logic.broadcast_weather_change(new)
                # The rain that has just been heard puts out the fires it
                # falls on (Food FO-T10). Imported here, as the racks are.
                from typeclasses import fire

                fire.read_all()
        except Exception:
            logger.log_trace()


# A room's wait before it is filled again (Dangerous Rooms DRD8 (3), DR-T3):
# the seconds a species must have been missing, and when each first was.
SPAWN_WAIT = "spawn_wait"
MISSING_SINCE = "spawn_missing_since"


def _now():
    """
    The server's runtime, `gametime.runtime()`: the clock a room's wait is
    counted in (DRD8 (3)). Evennia saves it every minute and at a stop, so a
    reload or a restart does not start a wait again; it stands still while
    the server is down, as the wound clocks' does (HL11), so a wait is time
    the world was up. Tests move `gametime.SERVER_RUNTIME`, not this.
    """
    return gametime.runtime()


class CreatureSpawnScript(Script):
    """
    Global respawn ticker. Registered via settings.GLOBAL_SCRIPTS, so it is
    auto-created on first server start and re-created if ever deleted.

    Keeps creature populations topped up in rooms that opt in. A room opts in
    with two pieces of config:

        room.db.spawn_creatures = {"rabbit": 3}   # prototype_key -> target count
        room.tags.add("creature_spawn", category="room_flag")

    The tag is what makes this scale: the script queries only flagged rooms via
    search_tag, never the whole world -- important as the map grows toward the
    long-term Daggerfall-scale vision. The dict key is a creature prototype_key,
    which by convention equals that creature's species tag (rabbit carries
    tags=[("rabbit", "creature")]; tests/test_creature_spawn.py holds every
    creature prototype to it), so a species can be counted cheaply.

    A room counts its creatures by home, not by presence (Combat Design DR7
    (4), (5); Dangerous Rooms DR-T2): a creature spawned here has this room
    for its home, and is counted wherever it stands, so a room is not filled
    again while its rabbit hides in the temple or its wolf is out (OQ-HV2).
    A creature whose home is Limbo or nothing is no room's. A dead one has
    been deleted by `at_death` and is in no query; one that lies OUT or
    DYING is still there, and counted.

    Spawning is *sparse*: at most one creature per species per room per tick, so
    a depleted room refills gradually instead of a whole herd popping in at once.

    A room may also wait before it is filled again (Dangerous Rooms DRD8 (3),
    DR-T3): `room.db.spawn_wait`, in real seconds of the server's runtime
    (`_now`). The first tick that finds a species short stamps it in
    `room.db.spawn_missing_since` ({species: runtime}) and fills nothing; a
    tick fills once the wait has passed and removes the stamp, so a species
    still short waits a whole wait again, from the tick that stamps it anew:
    one creature per species per wait. A tick that finds the count whole
    removes the stamp too. The stamp is an Attribute, so a restart does not
    start a wait again. A room without the Attribute, or with 0, is filled as
    soon as it is short and has no stamp read or written; a wait that is no
    number of seconds (negative, text, True) fills nothing. No hook at a
    death: the wait counts from the tick that finds the creature missing.
    """

    def at_script_creation(self):
        self.key = "creature_spawn"
        self.desc = "Maintains creature populations in spawn-flagged rooms"

    def at_repeat(self):
        """Top up each flagged room by at most one creature per species."""
        try:
            for room in search_tag("creature_spawn", category="room_flag"):
                config = room.db.spawn_creatures
                if not isinstance(config, Mapping):
                    continue
                for prototype_key, target in config.items():
                    if not isinstance(target, int) or target <= 0:
                        continue
                    short = self._count_species(room, prototype_key) < target
                    if self._may_fill(room, prototype_key, short):
                        self._spawn_one(prototype_key, room)
        except Exception:
            # One bad room must never kill the ticker for everyone else.
            logger.log_trace()

    @staticmethod
    def _count_species(room, species):
        """
        Creatures of `species` (by species tag) whose home is `room`, wherever
        they stand: one query, never a walk of the world or of the room.
        """
        return search_tag(species, category="creature").filter(db_home=room).count()

    @staticmethod
    def _may_fill(room, species, short):
        """
        Whether a tick may fill `room` with one `species` now: when it is
        `short` and the room has no wait, or has been short for its wait
        (DRD8 (3)). Writes and removes the species' stamp as it goes.
        """
        wait = room.attributes.get(SPAWN_WAIT)
        if wait is None or (wait == 0 and not isinstance(wait, bool)):
            return short
        if isinstance(wait, bool) or not isinstance(wait, (int, float)) or wait < 0:
            return False
        stamps = dict(room.attributes.get(MISSING_SINCE) or {})
        if species not in stamps and not short:
            return False
        if not short:
            del stamps[species]
            CreatureSpawnScript._write_stamps(room, stamps)
            return False
        now = _now()
        since = stamps.get(species)
        if since is None:
            stamps[species] = now
            CreatureSpawnScript._write_stamps(room, stamps)
            return False
        if now - since < wait:
            return False
        del stamps[species]
        CreatureSpawnScript._write_stamps(room, stamps)
        return True

    @staticmethod
    def _write_stamps(room, stamps):
        """Store a room's stamps, or remove the Attribute when none is left."""
        if stamps:
            room.attributes.add(MISSING_SINCE, stamps)
        else:
            room.attributes.remove(MISSING_SINCE)

    @staticmethod
    def _spawn_one(species, room):
        """Spawn a single creature of `species` into `room`, silently."""
        spawned = spawn(species)
        if not spawned:
            logger.log_err(f"CreatureSpawnScript: unknown prototype '{species}'")
            return
        # Home first: the spawner gives settings.DEFAULT_HOME, and the room
        # counts by home (DR7 (4)). Then a direct location set = silent
        # placement (no 'a rabbit arrives' spam every interval). Bypassing
        # move hooks is intentional for ambient spawning.
        spawned[0].home = room
        spawned[0].location = room
        # W4.2b: silent in the text, not in the panel -- the room's viewers
        # still get the new list. Soon, so a top-up of several spawns into
        # one room sends one snapshot per viewer.
        client_state.push_room_soon(room)
        # DR3 (Dangerous Rooms DR-T15, DRD6): placed with no hook, it calls
        # the look itself.
        creature_turn.look_about_soon(room)


class EconomyLedgerScript(Script):
    """
    Global mint/burn ledger for the currency economy (Stage 4, A.2).

    Registered via settings.GLOBAL_SCRIPTS, so it is auto-created on first
    server start and re-created if ever deleted -- including after a full
    development-database reset, which needs no migration path as a result.

    Has NO interval: this is pure storage, not a ticker. It is a Script only
    because a global Script is the right home for world-level state that
    belongs to no object (the WeatherScript precedent above).

    State (persistent Attributes):
        db.entries (list): append-only mint/burn records. See world/economy_log.py
            for the entry shape and for why transfers are deliberately absent.
        db.minted  (int): running total of Copper ever minted.
        db.burned  (int): running total of Copper ever burned.

    The running totals are NOT redundant with db.entries. An append-only list in
    an Attribute deserialises wholesale on every access, so deriving totals from
    it would make the audit invariant -- the frequent reader -- cost O(entries).
    Only append() touches the list. world/economy_log.recompute_totals() is the
    repair path if the two ever disagree.
    """

    def at_script_creation(self):
        self.key = "economy_ledger"
        self.desc = "Mint/burn ledger for the currency economy"
        # persistent comes from GLOBAL_SCRIPTS, which is authoritative; we only
        # seed initial state here. Guarded so a re-run cannot wipe a live
        # ledger -- same idempotency rule as every backfill in this project.
        if self.db.entries is None:
            self.db.entries = []
            self.db.minted = 0
            self.db.burned = 0

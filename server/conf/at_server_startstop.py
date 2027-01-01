"""
Server startstop hooks

This module contains functions called by Evennia at various
points during its startup, reload and shutdown sequence. It
allows for customizing the server operation as desired.

This module must contain at least these global functions:

at_server_init()
at_server_start()
at_server_stop()
at_server_reload_start()
at_server_reload_stop()
at_server_cold_start()
at_server_cold_stop()

"""
import importlib

from evennia import TICKER_HANDLER
from world.survival_ticker import deplete_all_survival_traits
from world.garment_wear import wear_all_garments

# Survival depletion ticker interval (real seconds): 10 real minutes,
# 40 game-minutes @ TIME_FACTOR 4. The webclient's `world` snapshot is re-sent
# on each tick (webclient decomposition WC9). Pinned by
# tests/test_server_startstop.py.
SURVIVAL_TICK_INTERVAL = 600

# Garment wear ticker interval (real seconds): 3 real hours = 12 game-hours
# @ TIME_FACTOR 4, giving a common-worn garment ~3.6 game-weeks (the
# calibration in world/garment_wear.py). To watch wear in a dev session, call
# `wear_all_garments()` from @py instead of shortening this: a shortened value
# shipped in every merge from 2026-07-02 until 2026-11-07. Pinned by
# tests/test_server_startstop.py.
WEAR_TICK_INTERVAL = 10800

# The grid's room and exit classes (World Grid Foundation XG-T4). Imported at
# every start, because the contrib's builder commands look a room up through
# `XYZRoom.objects` (xyzgrid/commands.py `CmdXYZTeleport.parse`), a family
# query that sees only the subclasses this process has imported
# (evennia/typeclasses/managers.py `_get_subclasses`). After a reload nothing
# had imported this module until a grid room was loaded, so
# `teleport (1,0,alpha_north)` found no room that was there. Pinned by
# tests/test_server_startstop.py.
GRID_TYPECLASSES = "typeclasses.gridrooms"

def at_server_init():
    """
    This is called first as the server is starting up, regardless of how.
    """
    pass


def at_server_start():
    """
    This is called every time the server starts up, regardless of
    how it was shut down.
    """
    # Survival depletion ticker. Re-adding with the same
    # interval+callback+idstring overwrites that one subscription in place.
    # Two caveats (BACKLOG *at_server_start ticker re-adds wipe every other
    # persistent ticker*): each add saves over the stored tickers before
    # TICKER_HANDLER.restore() runs, so every other persistent ticker is lost
    # at each start; and the interval is part of the key, so a changed
    # interval is a new subscription -- today the old one goes with the rest.
    TICKER_HANDLER.add(
        interval=SURVIVAL_TICK_INTERVAL,
        callback=deplete_all_survival_traits,
        idstring="survival",
        persistent=True,
    )

    # Garment wear ticker. Same idempotent re-add pattern; distinct idstring.
    # `window` reaches the callback as a keyword (kwargs are not part of the
    # ticker's key): a fight within one interval makes the next wear harsher
    # (Gear GR20), and garment_wear does not import this module to learn it.
    TICKER_HANDLER.add(
        interval=WEAR_TICK_INTERVAL,
        callback=wear_all_garments,
        idstring="garment_wear",
        persistent=True,
        window=WEAR_TICK_INTERVAL,
    )

    # The grid's classes, before any command can look a grid room up (see
    # GRID_TYPECLASSES). Imported at the call, for the reason given below.
    importlib.import_module(GRID_TYPECLASSES)

    # DR3's fifth event (Dangerous Rooms DR-T15): the creatures with a temper
    # look about, and those away from home set their walk again (OQ-DR9).
    # Runs after a reload as after a cold start (Evennia server/service.py
    # `run_init_hooks`); each part logs its own fault. Imported at the call:
    # this module is loaded before Evennia's commands, which `world.fight`
    # reaches through the dice contrib.
    from world import creature_turn
    creature_turn.at_start()


def at_server_stop():
    """
    This is called just before the server is shut down, regardless
    of it is for a reload, reset or shutdown.
    """
    pass


def at_server_reload_start():
    """
    This is called only when server starts back up after a reload.

    Whoever slept through it is armed again (Sleep and Bedroll NI-T3). Imported
    at the call, as `at_server_start` does.
    """
    from world import sleep
    sleep.at_reload()


def at_server_reload_stop():
    """
    This is called only time the server stops before a reload.
    """
    pass


def at_server_cold_start():
    """
    This is called only when the server starts "cold", i.e. after a
    shutdown or a reset.
    """
    pass


def at_server_cold_stop():
    """
    This is called only when the server goes down due to a shutdown or
    reset.
    """
    pass

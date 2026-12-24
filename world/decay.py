"""
The decay clock (Decay Design DKP3-DKP5; Decay Clock Decomposition DK-T1).

Two counters of rot on the weather script, in effective game hours: the
*sheltered* one runs at the season's rate alone, the *exposed* one at season x
weather (DKP4). They only go forward. A thing that decays reads the counter its
place names and the counter's value when it was last settled (DK-T2), so its
age is the difference -- never the whole span since its birth times the rate
as it is now, which is the fault a corpse has today
(BACKLOG *Decay time can run backwards when the weather turns*).

A third counter, *drying*, goes forward only in weather that dries (Food
Decomposition FOD5, FO-T7): at the exposed counter's rate when it is clear,
at half of it in fog, and not at all in rain or snow (`DRYING_RATES`), so the
season scales drying as it scales rot. It is no place's counter: `place()`
never answers it, and no record reads it. What hangs to dry will compare it
with its value when it was hung (FO-T8).

One writer, `advance()` (DKD2). It books the span since the stamp at the rates
frozen at the stamp, then reads the rates anew and freezes them. The weather
script calls it at every wake, and the weather's one setter,
`WeatherScript.set_weather`, calls it right after the write, so the span up to
a change of weather is booked at the old weather's rate and the span after it
at the new one's. A change of season takes effect at the next wake, at most
one wake late (DKD2's adaptation, named).

A read, `counter()`, is the counter plus the span since the stamp at the
frozen rate: no write except the seeding below, O(1), exact between two wakes.

The state is three Attributes on the weather script (`STATE_ATTRIBUTES`),
seeded at first use, so a weather script that already exists on a database
needs nothing run on it. A script seeded before the drying counter has two of
the three: the one that is missing reads 0, and so does its frozen rate, until
the next `advance()` writes all three. Not the rate as it is now: the weather's
setter writes the new weather before it calls `advance()`, so the span up to
the change would be booked at the new weather's rate, and a reading made
before a rain would fall when the rain began.

The stamp is in absolute game seconds (`world.gametime_utils`), the clock a
corpse's `death_time` is in; it stands still while the server is down. The
weather's wake is in real seconds, so it is never the measure: the span is.
A game clock that steps back -- the runtime Evennia saves once a minute can
lose up to a minute at a crash -- gives a span of 0, and the stamp keeps the
later time, so no stretch of game time is booked twice.

An item's record (DKD3). A thing that decays carries one Attribute,
`db.decay` (`RECORD_ATTR`), a dict of four keys written whole and never one
key at a time: `used`, the effective game hours it has used; `counter`, the
counter its place reads; `factor`, its place's factor; and `anchor`, that
counter's value when the record was last written. Its age is
`used + (counter now - anchor) x factor`. The place is frozen in the record:
a move, or a cellar flag set or cleared, counts from the next settle, and
not back to the last one.

The place (`place()`): the outermost room the thing is in, through any
carrier or container; indoors (`is_indoor`) reads the *sheltered* counter and
outdoors the *exposed* one; a cellar (`is_cold_storage`) is factor 0.25 and
any other room 1. A thing in no room at all -- created with no location, or
given `location = None` raw -- reads *exposed* at factor 1 (OQ-DK2): nowhere
is never a cellar.

The holder's term (Food Decomposition FOD2, FOD3; Storage DP1). The walk out
to the room also notes the first body it passes (`is_body()`, asked of the
thing and never its class, OQ-FO1): that body is the holder, and a thing
with a holder has a place of its own whatever the room. Carried by a
character with a player, or by a creature, it reads *sheltered* at factor 1:
rain does not reach a pack, and since the row is the same in every room, a
carrier who walks from the rain in under a roof runs no hook on what it
carries and needs none. A thing carried indoors reads the same -- a cellar
counts once the thing is put down, not while it is carried there. Carried
by a statue (`is_statue`, a reading and not a flag) it reads *sheltered* at
factor 0, so it does not age. Containers and corpses are no body and are
walked through: food in a chest in a pack has the pack's holder, food in a
chest on a floor reads the room, and food in a player's corpse rots at the
room's pace.

`start(obj, used=0.0)` writes the first record, and can give a thing an age at
birth (meat after its corpse, a fish born older). `age(obj)` is a pure read.
`settle(obj)` books the age to now and reads the place again: the one writer
of a record after its start. `age_by(obj, hours)` settles and adds hours, the
one way a test or the game makes a thing older at once (DKD5). `age` and
`settle` on a thing with no record raise ValueError: a thing that was never
started must not read as fresh.

`settle_carried(char)` settles every thing with a record that `char`
carries, inside containers too, bounded as the walk out is, and leaves a
thing with no record alone. It is the statue's book-keeping: a statue's
factor, like any place, counts from the next settle, so the events that turn
a character to stone and back call it (`Character.turn_to_stone`,
`at_post_puppet`; FO-T3). The death calls it on the body it fills, since
that move runs no hooks (`at_character_death`): any container can be given.

An event is what calls `settle`: a typeclass's `at_post_move`, which Evennia
runs after every `move_to` and once at an object's first save. A raw
assignment of `location` runs no hook and is not an event, so the span until
the next settle is counted at the old place's pace (Decay DKP15, a known hole;
the trade does it today, `world/barter.py:719`). `move_to(None)` returns before
any hook and leaves the thing where it was. The corpse is the first reader
(DK-T3): it starts its record in `at_object_creation`, settles it in
`at_post_move`, and adopts a body from before the clock at its first reading
with `rate_at` (`typeclasses/corpse.py`, `_adopted`).

The tables were moved here from `typeclasses/corpse.py` with their values, and
live only here; the death contract reads `fastest_rate()`.
"""

from world import gametime_utils

# Seasons and weathers not listed are neutral (1.0). Values from the
# harvesting design's environmental modifier table, as the corpse had them.
SEASON_RATES = {"winter": 0.5, "summer": 2.0}       # spring/autumn -> 1.0
WEATHER_RATES = {"raining": 1.5, "snowing": 0.5}    # clear/foggy   -> 1.0

# What the weather leaves of the exposed rate for drying (FOD5). Every weather
# is named (tests/test_decay.py holds it to `weather.WEATHER_STATES`); one with
# no row dries nothing, so a new wet weather cannot dry meat by default.
DRYING_RATES = {"clear": 1.0, "foggy": 0.5, "raining": 0.0, "snowing": 0.0}

# The counters' names. A decaying thing's record carries one of the first two.
SHELTERED = "sheltered"
EXPOSED = "exposed"
DRYING = "drying"
COUNTERS = (SHELTERED, EXPOSED, DRYING)

# The state, as Attributes on the weather script (named in its docstring).
COUNTERS_ATTR = "decay_counters"    # {name: effective game hours}
STAMP_ATTR = "decay_stamp"          # absolute game seconds, int
RATES_ATTR = "decay_rates"          # {name: rate frozen at the stamp}
STATE_ATTRIBUTES = (COUNTERS_ATTR, STAMP_ATTR, RATES_ATTR)

_SECONDS_PER_GAME_HOUR = 3600

# The item's record (DKD3): one Attribute, a dict written whole.
RECORD_ATTR = "decay"
COLD_STORAGE_FACTOR = 0.25          # a cellar's pace, as the corpse has it
NEUTRAL_FACTOR = 1.0
STATUE_FACTOR = 0.0                 # carried by a statue: frozen with it (FOD3)
_MAX_DEPTH = 32                     # a guard on the walk to the outermost room


def fastest_rate():
    """
    The largest rate the tables can give: the death contract's bound
    (DKD4). Absent seasons and weathers are neutral, hence the 1.0 in each max.
    """
    season = max([1.0, *SEASON_RATES.values()])
    weather = max([1.0, *WEATHER_RATES.values()])
    return season * weather


def rates(season=None, weather=None):
    """
    The three counters' rates as season and weather stand (or as given).

    Returns:
        dict: {SHELTERED: season rate, EXPOSED: season rate x weather rate,
            DRYING: the exposed rate x what the weather leaves for drying}.
    """
    if season is None:
        season = gametime_utils.get_season()
    if weather is None:
        weather = _weather()
    season_rate = SEASON_RATES.get(season, 1.0)
    exposed_rate = season_rate * WEATHER_RATES.get(weather, 1.0)
    return {
        SHELTERED: season_rate,
        EXPOSED: exposed_rate,
        DRYING: exposed_rate * DRYING_RATES.get(weather, 0.0),
    }


def advance(script=None):
    """
    Book the span since the stamp at the frozen rates, then freeze the rates
    as they stand now. The one writer of the counters (DKD2). A counter or a
    frozen rate the script does not have yet is 0, and all three are written.

    Does not swallow exceptions: its callers on the weather script catch a
    fault apart from the weather's roll and write (OQ-DK1).
    """
    script = script or _script()
    now = gametime_utils.get_absolute_gametime()
    _seed(script, now)
    stamp = script.attributes.get(STAMP_ATTR)
    span = _span(stamp, now)
    counters = script.attributes.get(COUNTERS_ATTR)
    frozen = script.attributes.get(RATES_ATTR)
    script.attributes.add(
        COUNTERS_ATTR,
        {
            name: float(counters.get(name, 0.0)) + span * float(frozen.get(name, 0.0))
            for name in COUNTERS
        },
    )
    script.attributes.add(STAMP_ATTR, max(int(stamp), now))
    script.attributes.add(RATES_ATTR, rates(weather=script.db.current_weather or "clear"))


def counter(name, script=None):
    """
    The counter `name` as of now: its booked value plus the span since the
    stamp at the frozen rate. Seeds the state at first use; otherwise no write.
    A counter the script does not have yet reads 0 until the next `advance()`.
    """
    script = script or _script()
    now = gametime_utils.get_absolute_gametime()
    _seed(script, now)
    span = _span(script.attributes.get(STAMP_ATTR), now)
    booked = float(script.attributes.get(COUNTERS_ATTR).get(name, 0.0))
    return booked + span * float(script.attributes.get(RATES_ATTR).get(name, 0.0))


def room_of(obj):
    """
    The outermost room `obj` is in, through any carrier or container; None
    when it is in no room at all.
    """
    return _walk(obj)[0]


def holder_of(obj):
    """
    The body that carries `obj`, however deep in containers: the first body
    on the way out (`_is_body`), or None when nothing carries it. Who is told
    when a carried thing ends (Food Decomposition FO-T6).
    """
    return _walk(obj)[1]


def _walk(obj):
    """
    The way out from `obj` to its room, walked once: (room, holder).

    `room` is as `room_of` gives it. `holder` is the first body passed on
    the way (`_is_body`), None when nothing carries `obj`.
    """
    holder = None
    here = obj.location
    for _ in range(_MAX_DEPTH):
        if here is None:
            return None, holder
        if holder is None and _is_body(here):
            holder = here
        if here.location is None:
            return here, holder
        here = here.location
    return here, holder


def _is_body(here):
    """
    Whether `here` carries what is in it: a character or a creature
    (`is_body()`, Close Combat ML-T14b; OQ-FO1). A method, so it is called;
    a location with no `is_body` at all carries nothing.
    """
    is_body = getattr(here, "is_body", None)
    return is_body is not None and bool(is_body())


def place(obj):
    """
    Where `obj` is, as the clock reads it: (counter name, factor).
    Carried, sheltered at 1, or 0 by a statue (the holder's term, FOD2,
    FOD3); else indoors is sheltered, outdoors and nowhere exposed, and a
    cellar is 0.25.
    """
    room, holder = _walk(obj)
    if holder is not None:
        statue = getattr(holder, "is_statue", False)
        return SHELTERED, STATUE_FACTOR if statue else NEUTRAL_FACTOR
    if room is None:
        return EXPOSED, NEUTRAL_FACTOR
    name = SHELTERED if room.db.is_indoor else EXPOSED
    factor = COLD_STORAGE_FACTOR if room.db.is_cold_storage else NEUTRAL_FACTOR
    return name, factor


def rate_at(obj):
    """
    The rate at `obj`'s place now, season and weather as they stand: what a
    corpse from before the clock is adopted at (DKD5, DK-T3).
    """
    name, factor = place(obj)
    return rates(weather=_weather())[name] * factor


def start(obj, used=0.0):
    """Give `obj` its first record, with `used` effective hours already used."""
    _write(obj, float(used))


def age(obj):
    """Effective game hours `obj` has used, read from its record. No write."""
    record = _record(obj)
    elapsed = counter(record["counter"]) - float(record["anchor"])
    return float(record["used"]) + elapsed * float(record["factor"])


def settle(obj):
    """Book `obj`'s age to now and read its place again."""
    _write(obj, age(obj))


def age_by(obj, hours):
    """Settle `obj`, then add `hours` effective hours to its age (DKD5)."""
    _write(obj, age(obj) + float(hours))


def settle_carried(char):
    """
    Settle everything `char` carries that has a record, containers included
    (FOD3): one call for a pack, on the events where its holder's term
    changes. `char` may be any container -- the death passes the body it
    filled with a move that ran no hooks. A thing with no record is left
    alone.

    Returns:
        int: how many things were settled.
    """
    settled = 0
    level = list(char.contents)
    for _ in range(_MAX_DEPTH):
        if not level:
            break
        deeper = []
        for thing in level:
            if thing.attributes.has(RECORD_ATTR):
                settle(thing)
                settled += 1
            deeper.extend(thing.contents)
        level = deeper
    return settled


def _write(obj, used):
    """Write the whole record: `used` hours, anchored at obj's place now."""
    name, factor = place(obj)
    obj.attributes.add(RECORD_ATTR, {
        "used": float(used),
        "counter": name,
        "factor": float(factor),
        "anchor": float(counter(name)),
    })


def _record(obj):
    record = obj.attributes.get(RECORD_ATTR)
    if record is None:
        raise ValueError(f"{obj!r} has no decay record; start() it first")
    return record


def _span(stamp, now):
    """Game hours from the stamp to now; never below 0 (a clock set back)."""
    return max(0, now - int(stamp)) / _SECONDS_PER_GAME_HOUR


def _seed(script, now):
    """Give a script with no clock its state: counters at 0, stamped now."""
    if script.attributes.get(STAMP_ATTR) is None:
        script.attributes.add(COUNTERS_ATTR, {name: 0.0 for name in COUNTERS})
        script.attributes.add(STAMP_ATTR, int(now))
        script.attributes.add(RATES_ATTR, rates(weather=script.db.current_weather or "clear"))


def _script():
    from evennia import GLOBAL_SCRIPTS
    return GLOBAL_SCRIPTS.weather


def _weather():
    return _script().db.current_weather or "clear"

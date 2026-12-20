"""
The decay clock (Decay Design DKP3-DKP5; Decay Clock Decomposition DK-T1).

Two counters on the weather script, in effective game hours: the *sheltered*
one runs at the season's rate alone, the *exposed* one at season x weather
(DKP4). They only go forward. A thing that decays will read the counter its
place names and the counter's value when it was last settled (DK-T2), so its
age is the difference -- never the whole span since its birth times the rate
as it is now, which is the fault a corpse has today
(BACKLOG *Decay time can run backwards when the weather turns*).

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
needs nothing run on it.

The stamp is in absolute game seconds (`world.gametime_utils`), the clock a
corpse's `death_time` is in; it stands still while the server is down. The
weather's wake is in real seconds, so it is never the measure: the span is.
A game clock that steps back -- the runtime Evennia saves once a minute can
lose up to a minute at a crash -- gives a span of 0, and the stamp keeps the
later time, so no stretch of game time is booked twice.

The tables were moved here from `typeclasses/corpse.py` with their values; the
corpse keeps its own copy until DK-T3, and `tests/test_decay.py` pins the two
equal for that one commit.
"""

from world import gametime_utils

# Seasons and weathers not listed are neutral (1.0). Values from the
# harvesting design's environmental modifier table, as the corpse had them.
SEASON_RATES = {"winter": 0.5, "summer": 2.0}       # spring/autumn -> 1.0
WEATHER_RATES = {"raining": 1.5, "snowing": 0.5}    # clear/foggy   -> 1.0

# The counters' names. A decaying thing's record will carry one of these.
SHELTERED = "sheltered"
EXPOSED = "exposed"
COUNTERS = (SHELTERED, EXPOSED)

# The state, as Attributes on the weather script (named in its docstring).
COUNTERS_ATTR = "decay_counters"    # {name: effective game hours}
STAMP_ATTR = "decay_stamp"          # absolute game seconds, int
RATES_ATTR = "decay_rates"          # {name: rate frozen at the stamp}
STATE_ATTRIBUTES = (COUNTERS_ATTR, STAMP_ATTR, RATES_ATTR)

_SECONDS_PER_GAME_HOUR = 3600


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
    The two counters' rates as season and weather stand (or as given).

    Returns:
        dict: {SHELTERED: season rate, EXPOSED: season rate x weather rate}.
    """
    if season is None:
        season = gametime_utils.get_season()
    if weather is None:
        weather = _weather()
    season_rate = SEASON_RATES.get(season, 1.0)
    return {
        SHELTERED: season_rate,
        EXPOSED: season_rate * WEATHER_RATES.get(weather, 1.0),
    }


def advance(script=None):
    """
    Book the span since the stamp at the frozen rates, then freeze the rates
    as they stand now. The one writer of the counters (DKD2).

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
        {name: float(counters[name]) + span * float(frozen[name]) for name in COUNTERS},
    )
    script.attributes.add(STAMP_ATTR, max(int(stamp), now))
    script.attributes.add(RATES_ATTR, rates(weather=script.db.current_weather or "clear"))


def counter(name, script=None):
    """
    The counter `name` as of now: its booked value plus the span since the
    stamp at the frozen rate. Seeds the state at first use; otherwise no write.
    """
    script = script or _script()
    now = gametime_utils.get_absolute_gametime()
    _seed(script, now)
    span = _span(script.attributes.get(STAMP_ATTR), now)
    booked = float(script.attributes.get(COUNTERS_ATTR)[name])
    return booked + span * float(script.attributes.get(RATES_ATTR)[name])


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

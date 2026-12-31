"""
The fire (Food Decomposition FO-T10; FOD6, Cooking CP1-CP3).

A fire is an object in a room, one to a room, made by `build fire` and fed by
`feed fire` (`commands/fire_commands.py`). It holds one moment, `burns_until`,
in absolute game seconds, and everything else about it is worked out at a
reading: whether it is lit, how much is left, its name, and whether its ash
is old enough to be swept. There is no script and no ticker.

Rain and snow put an outdoor fire out, for good. That happens when the
weather turns: both writers of the weather (`WeatherScript.at_repeat` and the
admin command `weather`) call `read_all` once the weather's own line has been
heard. Until FO-T10's STOPP 0 only a reading was to do it (FOD6), which made
it the looking that put a fire out: measured against the game's own weather,
a fire of twelve hours burned to its end 9 times in 100 if it was watched,
and 67 in 100 if no one looked before then (OQ-FO13; Adam, 2026-12-23). A
reading still does it, for a fire the turn of the weather missed, and says
nothing: the look that follows says what put it out.

Beside a shelter that stands (`typeclasses/shelter.py`) it burns through both,
and can be lit in them (Shelter ROD2; RO-T4). It takes no place there. When
the shelter ends in the rain the fire is read at once and its room told, as at
the weather's turn: `LeanTo.crumble` and `Tent.take_down` call `read_in`.

Its state shows in its display name, so the room's list and the webclient's
panel both follow it with no field of their own (OQ-FO12). The key stays
`fire`, which is what a player types.

While it is lit it takes away cold (Cold and Heat THD4): `radiant_warmth` is
read by `world/thermal.py`, and the players in the room are reckoned anew when
it is built and when the weather takes it. One that burns out by itself tells
nobody; the next survival tick does.
"""

from evennia import AttributeProperty
from evennia.utils import logger

from typeclasses import shelter
from typeclasses.objects import Object
from world import activity_log, client_state, gametime_utils, thermal, weather

HOUR = 3600

# Game hours a length of wood burns, and lengths to build with (Food
# Decomposition §3; Cooking CQ8). Two lengths are four game hours, one real
# hour at TIME_FACTOR 4.
WOOD_HOURS = 2
BUILD_WOOD = 2
# What a fire can hold, in hours. A length that would not all fit is refused
# and not spent. Under open sky the rain seldom lets a fire burn this long; the
# cap is there for one under a roof or beside a shelter.
CAP_HOURS = 12
# Hours its ash lies before it is swept.
COLD_HOURS = 6

# Stacks of cold a lit fire takes from everyone in its room.
RADIANT_WARMTH = 3

# The weathers that put a fire out: what the room reads as it happens, and
# what a look at the ash says after.
PUTS_OUT = {
    "raining": ("The rain beats down on the fire and puts it out.",
                "The rain put it out."),
    "snowing": ("The snow smothers the fire.",
                "The snow put it out."),
}


def wet_over(room):
    """
    The weather over `room` that no fire burns in, "raining" or "snowing", or
    None: under a roof (`is_indoor`), in another weather, or nowhere.
    """
    if room is None or room.db.is_indoor:
        return None
    now = weather.get_current_weather()
    return now if now in PUTS_OUT else None


def wet_over_fire(room):
    """
    What of the weather over `room` reaches a fire there: `wet_over(room)`, or
    None beside a shelter that stands (Shelter ROD2). It is asked of every kind
    of shelter, and takes no place in one.
    """
    state = wet_over(room)
    return None if state and shelter.stands_in(room) else state


def fire_in(room):
    """The fire in `room`, lit or cold, or None. A lit one before a cold."""
    fires = [obj for obj in room.contents if obj.is_typeclass(Fire, exact=False)]
    return next((fire for fire in fires if fire.is_lit), fires[0] if fires else None)


def burn_by(fire, hours):
    """
    Let `fire` have burned, or lain cold, `hours` hours more. The one
    expression a test and the in-game protocol share, as `decay.age_by` is
    for an age (DKD5).
    """
    fire.burns_until -= int(hours * HOUR)


def read_in(room):
    """
    Read the fires in `room` aloud. Called when a shelter there is gone, with
    whatever that says said first. A fault is logged and never raised: the
    shelter is gone all the same.
    """
    for thing in list(room.contents):
        if thing.is_typeclass(Fire, exact=False):
            try:
                thing.read_aloud()
            except Exception:
                logger.log_trace(f"fire.read_in: {thing.dbref} was not read")


def read_all():
    """
    Put out every fire the weather now falls on, and tell its room. Called
    when the weather has turned. A lean-to past its life beside one, or a tent
    worn through, is ended first, and takes its fire with it. A fault in one fire is logged and does
    not keep the others from being read.
    """
    if weather.get_current_weather() not in PUTS_OUT:
        return
    for fire in Fire.objects.all():
        try:
            if fire.location:
                shelter.end_fallen(fire.location)
            fire.read_aloud()
        except Exception:
            logger.log_trace(f"fire.read_all: {fire.dbref} was not read")


class Fire(Object):
    """
    A fire of wood. Made cold: whoever makes one calls `kindle()`. One that
    was never kindled reads as ash of long ago, and the next sweep ends it.
    """

    # The moment it goes out, or went out, in absolute game seconds.
    burns_until = AttributeProperty(0, autocreate=True)
    # What put it out before its time, a key of PUTS_OUT, and the hours of
    # burning that were lost to it; for the look and for the log.
    put_out_by = AttributeProperty(None, autocreate=False)
    hours_lost = AttributeProperty(0, autocreate=False)

    BLAZING, LOW, EMBERS, ASH = (
        "blazing fire", "fire burning low", "bed of embers", "patch of cold ash")
    # A fire blazes with more than this left, and has flames with this or more.
    LOW_AT = 2
    EMBERS_BELOW = 0.5
    DESCS = {
        BLAZING: "Flames climb over the stacked wood, and the heat of them "
                 "pushes at your face.",
        LOW: "The wood has burned down to its last length, and small flames "
             "lick along it. It could do with more.",
        EMBERS: "The flames are gone. What is left glows red under a skin of "
                "ash, and will not glow for long.",
        ASH: "Grey ash and the black ends of the wood, cold to the touch.",
    }
    SCATTERED = "|xThe cold ash of a fire has scattered.|n"

    def at_object_creation(self):
        super().at_object_creation()
        self.locks.add("get:false()")
        self.db.get_err_msg = "A fire stays where it was built."

    # --- the reading ---

    def read(self):
        """
        Put this fire out if rain or snow falls on it (CP3). One way: the
        moment is written, so fair weather after does not light it again.

        One beside a lean-to past its life, or a tent the weather has just worn
        through, is left to burn until that has ended, which is asked for here
        and comes on the reactor's next turn: so the room reads what happened,
        in the order it did. The lean-to is
        not ended here, since a reading comes in the middle of a list of what
        the room holds, and the lean-to may be further down it.

        Returns:
            str or None: the weather that put it out at this reading.
        """
        now = gametime_utils.get_absolute_gametime()
        if self.burns_until <= now:
            return None
        state = wet_over_fire(self.location)
        if state is None or shelter.end_fallen_soon(self.location):
            return None
        self.hours_lost = (self.burns_until - now) / HOUR
        self.put_out_by = state
        self.burns_until = now
        client_state.push_room_soon(self.location)
        return state

    def read_aloud(self):
        """
        Read this fire, and tell its room if that put it out: the fire's line,
        then what the cold does to those who sat there.
        """
        state = self.read()
        if state:
            self.location.msg_contents(PUTS_OUT[state][0])
            thermal.apply_to_room(self.location)

    @property
    def hours_left(self):
        """Game hours it has left to burn, 0 when it is out."""
        self.read()
        return max(0, self.burns_until - gametime_utils.get_absolute_gametime()) / HOUR

    @property
    def is_lit(self):
        """True while it burns, embers included."""
        return self.hours_left > 0

    def radiant_warmth(self):
        """The stacks of cold it takes away: the same from blaze to embers."""
        return RADIANT_WARMTH if self.is_lit else 0

    @property
    def is_expired(self):
        """
        True once the ash has lain cold for COLD_HOURS. This decides and
        never deletes; the sweep and a look hand the end to `crumble()`.
        """
        self.read()
        cold = gametime_utils.get_absolute_gametime() - self.burns_until
        return cold >= COLD_HOURS * HOUR

    @property
    def word(self):
        """Its state in words, by what is left."""
        left = self.hours_left
        if left <= 0:
            return self.ASH
        if left < self.EMBERS_BELOW:
            return self.EMBERS
        return self.LOW if left <= self.LOW_AT else self.BLAZING

    # --- what is done to it ---

    def kindle(self):
        """Light it with BUILD_WOOD lengths, new or on its own cold ash."""
        self.burns_until = (
            gametime_utils.get_absolute_gametime() + BUILD_WOOD * WOOD_HOURS * HOUR)
        self.put_out_by = None
        self.hours_lost = 0
        client_state.push_room_soon(self.location)

    def feed(self):
        """
        Lay one length on. Read and written in one step, so two who feed it
        at once both count. The caller has seen that it is lit.

        Returns:
            bool: False, with nothing changed, if the length does not all fit.
        """
        if self.hours_left + WOOD_HOURS > CAP_HOURS:
            return False
        self.burns_until += WOOD_HOURS * HOUR
        client_state.push_room_soon(self.location)
        return True

    def crumble(self, tell=True):
        """
        End this fire: the single writer of its end (P-2), as a corpse's and
        a food's `crumble()` are. The room gets one line, unless the caller
        says it (`tell=False`).

        One `crumble` line in the activity log: `put_out_by`, the weather that
        took it or None, and `hours_lost`, the burning that went with it. A
        fire that was lit again tells only of its last burning.

        Returns:
            bool: True if the fire ended, False if it was already gone.
        """
        if not self.pk:
            return False
        if tell and self.location:
            self.location.msg_contents(self.SCATTERED)
        activity_log.record(
            "crumble", self, put_out_by=self.put_out_by, hours_lost=self.hours_lost)
        self.delete()
        return True

    # --- how it reads ---

    def get_display_name(self, looker=None, **kwargs):
        """The state's word: the key is what is typed, not what is seen."""
        return self.word

    def get_display_desc(self, looker, **kwargs):
        """The state's description, and what put it out, if something did."""
        word = self.word
        lines = [self.DESCS[word]]
        if word == self.ASH and self.put_out_by:
            lines.append(PUTS_OUT[self.put_out_by][1])
        return "\n".join(lines)

    def return_appearance(self, looker, **kwargs):
        """A look at ash past its time ends it, and shows that in its place."""
        if self.is_expired:
            self.crumble(tell=False)
            return self.SCATTERED
        return super().return_appearance(looker, **kwargs)

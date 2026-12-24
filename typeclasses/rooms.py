"""
Room

Rooms are simple containers that has no location of their own.

Extended Room Integration:
- Supports 13-month fantasy calendar with custom seasons
- 24-hour day/night cycle with 7 time-of-day periods
- State-based room descriptions (weather, events, etc)
- Room details (virtual lookable objects)
- Random room echoes

Time/Season detection:
    All time-of-day and season queries delegate to
    world/gametime_utils.py, which is the single source of truth
    for in-game time. ExtendedRoom's built-in detection assumes a
    12-month real-world calendar and would break on our 13-month
    year, so we override get_time_of_day() and get_season() below.

Season Mapping (matches settings.py):
- Spring (84 days): Frostmelt, Greenrise, Bloomtide
- Summer (112 days): Brightdawn, Sunpeak, Harvestwarm, Goldendays
- Autumn (84 days): Leaffall, Emberwind, Darkening
- Winter (84 days): Frosthold, Deepsnow, Icewane

Time of Day (7 periods, defined canonically in world/gametime_utils.py):
- Night: 20:00 - 04:00 (wraps midnight)
- Dawn: 04:00 - 06:00
- Morning: 06:00 - 09:00
- Day: 09:00 - 12:00
- Afternoon: 12:00 - 15:00
- Evening: 15:00 - 18:00
- Dusk: 18:00 - 20:00

Description Priority (from most to least specific):
1. Time + Season + State (e.g., "night" + "winter" + "snowing")
2. Time + Season (e.g., "morning" + "spring")
3. Season + State (e.g., "summer" + "hot")
4. Time only (e.g., "afternoon")
5. Season only (e.g., "autumn")
6. State only (e.g., "raining")
7. Base description (fallback)
"""

from evennia.objects.objects import DefaultRoom
from evennia.utils import logger
from evennia.utils.utils import iter_to_str
from evennia.contrib.grid.extended_room import ExtendedRoom

from .objects import ObjectParent

from world import client_state
from world import creature_turn
from world import distance
from world import room_fragments
from world import room_layers
from world import room_text
from world import gametime_utils
from world import weather as weather_logic


# Known by its path, as the corpse knows the coin pile: no import of the class.
_FOOD = "typeclasses.consumables.Food"

class Room(ObjectParent, ExtendedRoom, DefaultRoom):
    """
    Extended Room with seasonal and time-of-day descriptions.

    Rooms are like any Object, except their location is None
    (which is default). They also use basetype_setup() to
    add locks so they cannot be puppeted or picked up.

    Calendar System:
    ----------------
    - 13 months per year (not 12)
    - 28 days per month (4 weeks)
    - 364 days per year total
    - Extended summer season (4 months instead of 3)

    Usage Examples:
    ---------------

    Setting seasonal descriptions:
        @desc/spring The meadow bursts with colorful wildflowers.
        @desc/summer Dry grass crunches beneath your feet in the heat.
        @desc/autumn Red and gold leaves carpet the ground.
        @desc/winter Fresh snow blankets everything in pristine white.

    Setting time-of-day descriptions:
        @desc/dawn The first light of dawn paints the sky pink and gold.
        @desc/morning The morning sun illuminates the clearing.
        @desc/afternoon The midday heat shimmers off the rocks.
        @desc/dusk Long shadows stretch across the ground.
        @desc/night The stars shine brightly overhead.

    Combining time and season (most specific):
        @desc/morning/spring The dawn chorus fills the air as birds welcome spring.
        @desc/night/winter The frozen stars glitter in the cold winter night.

    Using state-based embedded tags:
        @desc A forest clearing.
              $state(morning, Morning mist rises from the damp earth.)
              $state(night, Moonlight filters through the canopy above.)
              $state(raining, Rain drips from the leaves all around.)
              $state(snowing, Snowflakes drift down through the branches.)

    Adding room details (virtual lookable objects):
        detail tree = An ancient oak with carved initials: "PW 2024"
        detail stream = Crystal-clear water burbles over smooth stones.
        detail sky = $state(dawn, The sky glows orange and pink.)
                     $state(night, Stars glitter like diamonds.)

    Setting room states (weather, conditions):
        roomstate flooded   (toggle a custom state on/off)
        @desc/flooded Water covers the floor ankle-deep.
        roomstate raining   (weather system will do this automatically)
        @desc/raining Rain falls steadily all around.

    Adding random atmospheric echoes:
        @py self.location.db.room_messages = ["A bird calls.", "Wind rustles leaves."]
        @py self.location.room_message_rate = 120  # seconds between messages
        @py self.location.start_repeat_broadcast_messages()

    Querying room state:
        time                        # Shows current time and season
        @py self.location.get_time_and_season()  # Returns ('morning', 'spring')
        @py self.location.get_season()           # Returns 'spring'
        @py self.location.get_time_of_day()      # Returns 'morning'

    See mygame/typeclasses/objects.py for a list of
    properties and methods available on all Objects.
    """

    # ============================================================
    # Calendar Configuration (matches settings.py)
    # ============================================================

    months_per_year = 13
    hours_per_day = 24

    # Season definitions as fractions of the year (0.0 - 1.0)
    # Based on 364-day year (13 months × 28 days)
    # Matches SEASON_MONTHS from settings.py:
    #   Spring: [1, 2, 3]    = Frostmelt, Greenrise, Bloomtide
    #   Summer: [4, 5, 6, 7] = Brightdawn, Sunpeak, Harvestwarm, Goldendays
    #   Autumn: [8, 9, 10]   = Leaffall, Emberwind, Darkening
    #   Winter: [11, 12, 13] = Frosthold, Deepsnow, Icewane
    seasons_per_year = {
        "spring": (0.0, 84 / 364),  # Days 1-84 (Months 1-3)
        "summer": (84 / 364, 196 / 364),  # Days 85-196 (Months 4-7) ← EXTENDED
        "autumn": (196 / 364, 280 / 364),  # Days 197-280 (Months 8-10)
        "winter": (280 / 364, 1.0),  # Days 281-364 (Months 11-13)
    }

    # Time of day definitions, kept here for ExtendedRoom compatibility
    # (e.g. so the @desc command recognizes these period names).
    # The CANONICAL detection logic lives in world/gametime_utils.py;
    # see get_time_of_day() override below.
    #
    # 7 periods. `night` wraps midnight (20:00-04:00) but ExtendedRoom
    # expects a single (start, end) tuple per key, so we list the
    # 20:00-24:00 portion here as a placeholder. The full wrapping
    # range is implemented in gametime_utils.TIMES_OF_DAY.
    times_of_day = {
        "night":     (20 / 24, 1.0),    # placeholder; full range wraps
        "dawn":      (4 / 24, 6 / 24),  # 04:00-06:00
        "morning":   (6 / 24, 9 / 24),  # 06:00-09:00
        "day":       (9 / 24, 12 / 24), # 09:00-12:00
        "afternoon": (12 / 24, 15 / 24),# 12:00-15:00
        "evening":   (15 / 24, 18 / 24),# 15:00-18:00
        "dusk":      (18 / 24, 20 / 24),# 18:00-20:00
    }

    # ============================================================
    # Time/Season Overrides — delegate to world/gametime_utils
    # ============================================================
    # ExtendedRoom's default get_time_of_day() and get_season() use
    # evennia.utils.gametime + datetime.fromtimestamp, which assumes
    # a 12-month real-world calendar and breaks on our 13-month year
    # (datetime cannot represent month=13).
    #
    # We override both to delegate to gametime_utils, which wraps
    # custom_gametime() and applies our calendar conventions.

    def get_time_of_day(self):
        """
        Return the current time-of-day period name as a string.

        One of: 'night', 'dawn', 'morning', 'day',
        'afternoon', 'evening', 'dusk'.

        Used by ExtendedRoom for selecting time-based descriptions
        (e.g. desc_morning, $state(night, ...) tags; Extended Room has no
        $timeofday() at Evennia 6.1.0, Evennia Reference §2.7).
        """
        return gametime_utils.get_time_of_day()

    def get_season(self):
        """
        Return the current season name as a string.

        One of: 'spring', 'summer', 'autumn', 'winter'.

        Used by ExtendedRoom for selecting seasonal descriptions
        (e.g. desc_winter, $state(summer, ...) tags).
        """
        return gametime_utils.get_season()

    @property
    def room_states(self):
        """
        Override: dynamically include the current time-of-day and
        season alongside manually-set room_state tags.

        Why this exists:
            ExtendedRoom's get_stateful_desc() and $state() FuncParser
            both check self.room_states (tag-based). The contrib does
            NOT automatically tag rooms with the current time-of-day;
            it only consults get_season() as a fallback in Stage 3 of
            the priority chain. That means desc_morning, desc_night,
            etc. never fire unless something has set the tag manually.

            We inject the current period auto-detected via our
            gametime_utils overrides, so descriptions and $state()
            fragments work without requiring a global ticker to write
            tags into the database every period.

        Behavior:
            - Time-of-day is auto-added unless one is already pinned
              manually (via `roomstate dawn` etc.). Manual wins.
            - Season is auto-added unless one is already pinned
              manually. Manual wins.
            - Custom states (raining, flooded, etc.) are unaffected.

        Returns:
            list: sorted state names (parent's tags + auto-detected).
        """
        states = list(super().room_states)
        times = set(self.times_of_day.keys())
        seasons = set(self.seasons_per_year.keys())

        # Inject current time-of-day if no time is manually pinned
        if not any(s in times for s in states):
            current_time = self.get_time_of_day()
            if current_time:
                states.append(current_time)

        # Inject current season if no season is manually pinned
        if not any(s in seasons for s in states):
            current_season = self.get_season()
            if current_season:
                states.append(current_season)

        # Inject global weather unless a weather state is manually pinned
        # (microclimate override — e.g. a swamp pinned 'foggy' ignores the
        # global weather). 'clear' is never injected: clear weather = the
        # room's normal desc, no fragment.
        weathers = set(weather_logic.WEATHER_STATES)
        if not any(s in weathers for s in states):
            current_weather = weather_logic.get_current_weather()
            if current_weather and current_weather != "clear":
                states.append(current_weather)

        return states

    # ============================================================
    # The fragment library's lines at a look (Biome Fragments BF6; BF-T6)
    # ============================================================

    def get_display_desc(self, looker, **kwargs):
        """
        Extended Room's text, and for a room with a `biome` the fragment
        library's lines after it (Biome Fragments Design BF6).

        The chain is asked first, as every room was before, so a room with
        no `biome` reads exactly as it did: the same text, character for
        character. A keyed room gets `world.room_layers.lines_for`'s lines
        after the chain's text, joined with one space in one paragraph
        (BF-T4, b); the text's own trailing whitespace is dropped first, so
        a line never follows a line break.

        What the room's own words are (BF-T6 STOPP 0, b): the text the chain
        shows, whatever rung answered, as it is shown -- after the legacy
        markup and the funcparser, so a `$state()` in it counts as it reads.
        A `desc` that is empty gives no own words and the base is laid
        (BFD3); a default text is own words, since the hook knows no default.
        A description for the season is also the room's own season, so no
        season line is laid; a description for a time of day or a weather
        takes that layer's line away; any other state's stands in the base's
        place alone.

        The library's lines are plain strings and are never passed to the
        funcparser (BF6): no markup of anyone's making reaches a line.

        Multiplayer: the hook reads and never writes, and holds nothing
        between looks. It adds no database query to today's one, since the
        Attributes it reads come from the room's cache.

        Args:
            looker (Object): who is looking.
            **kwargs: passed on to Extended Room's hook.

        Returns:
            str: the room's description.
        """
        text = super().get_display_desc(looker, **kwargs)
        biome = self.attributes.get("biome")
        if not biome:
            return text
        text = (text or "").rstrip()
        try:
            lines = self.fragment_lines(biome, text)
        except Exception:
            # A look must never fail for the library: the room's own text
            # stands, and the trace says why the lines are missing.
            logger.log_trace(f"Room {self.dbref}: fragment lines for {biome!r} failed.")
            return text
        return " ".join(part for part in (text, *lines) if part)

    def fragment_lines(self, biome, shown):
        """
        The fragment library's lines for this room now (BF6, BF-T4).

        Args:
            biome (str): the room's key.
            shown (str): the text the chain shows, as shown.

        Returns:
            tuple of str: the lines, in order; () for a key with no words.
        """
        states = self.room_states
        rung, state, _ = self.desc_source(states)
        season = _first_of(states, self.seasons_per_year)
        time_of_day = _first_of(states, self.times_of_day)
        weather = _first_of(states, weather_logic.WEATHER_STATES)
        if rung == "state" and state in self.times_of_day:
            time_of_day = None
        if rung == "state" and state in weather_logic.WEATHER_STATES:
            weather = None
        return room_layers.lines_for(
            room_layers.place_of(self), room_fragments.FRAGMENTS.get(biome),
            coast=bool(self.attributes.get("coast")),
            river=self.attributes.get("river") or None,
            season=season, time=time_of_day, weather=weather,
            indoors=bool(self.attributes.get("is_indoor")),
            own_words=shown,
            own_season=shown if rung == "season" else "",
        )

    def desc_source(self, states):
        """
        Which rung of Extended Room's chain answers now (BF-T6 STOPP 0, a).

        A mirror of `ExtendedRoom.get_stateful_desc`'s order at Evennia 6.1.0
        (`extended_room.py:356-417`, Evennia Reference §2.7), read on the
        room's cached Attributes instead of the chain's query:

        1. the first state, alphabetically, that is not a season and has a
           `desc_<state>` -- the legacy `"{roomstate}_desc"` is checked as
           the chain checks it, a literal key with no `f`, so it never
           answers in practice;
        2. the first season among the states, alphabetically, that has a
           `desc_<season>`;
        3. the current season's `desc_<season>`, or its legacy
           `<season>_desc`, which does answer;
        4. `desc`, or the fallback text when there is none.

        An empty description does not answer, as in the chain. The text is
        not taken from here: the chain is asked for it, and
        tests/test_room_fragments_hook.py holds this mirror to the chain's
        text on every rung, so an upgrade that changes the chain is seen.

        Args:
            states (list): `self.room_states`, read once by the caller.

        Returns:
            tuple: (rung, state, key) -- rung "state", "season" or "desc";
            the state or season that answered, or None; and the Attribute's
            key the text comes from.
        """
        seasons = self.seasons_per_year.keys()
        get = self.attributes.get
        for roomstate in sorted(states):
            if roomstate in seasons:
                continue
            for key in (f"desc_{roomstate}", "{roomstate}_desc"):
                if get(key):
                    return ("state", roomstate, key)
        if not seasons:
            return ("desc", None, "desc")
        for roomstate in sorted(states):
            key = f"desc_{roomstate}"
            if roomstate in seasons and get(key):
                return ("season", roomstate, key)
        season = self.get_season()
        for key in (f"desc_{season}", f"{season}_desc"):
            if get(key):
                return ("season", season, key)
        return ("desc", None, "desc")

    # ============================================================
    # Room Helper Methods
    # ============================================================

    def get_time_and_season(self):
        """
        Get current time and season information together.

        Convenience method for checking both at once.

        Returns:
            tuple: (time_of_day, season) as strings

        Example:
            >>> room.get_time_and_season()
            ('morning', 'spring')

            >>> time, season = self.location.get_time_and_season()
            >>> self.msg(f"It is {time} in {season}.")
        """
        return (self.get_time_of_day(), self.get_season())

    def get_display_name(self, looker, **kwargs):
        """
        Displays the name of the room.

        Can be customized to show current season or time in room name.

        Args:
            looker: The object looking at the room
            **kwargs: Additional arguments

        Returns:
            str: The room name
        """
        name = super().get_display_name(looker, **kwargs)

        # Uncomment to add season indicator to room names:
        # season = self.get_season().capitalize()
        # return f"{name} ({season})"

        # Or add both time and season:
        # time, season = self.get_time_and_season()
        # return f"{name} ({time.capitalize()}, {season.capitalize()})"

        return name

    def get_display_exits(self, looker, **kwargs):
        """
        Evennia's exits line, or "" when `room_lists=False` is passed (W5.4).

        `world.room_text.room_look` passes that kwarg through `at_look` so
        the description travels without the lists, which follow as their own
        `room_contents` message (WC4). The line itself stays Evennia's
        (DefaultObject.get_display_exits, with its `exit_order` sort); the
        exits it names are the ones `room_text.room_lists` returns, the same
        `filter_visible` call, held to it by tests/test_client_state.py
        TestRoomSnapshot.
        """
        if kwargs.get(room_text.LISTS_KWARG) is False:
            return ""
        return super().get_display_exits(looker, **kwargs)

    def get_display_characters(self, looker, **kwargs):
        """
        A line per awake character, with its pose (Names K8, NM14; NM-T8).

        *A broad-shouldered man is here.* -- each line is
        `room_text.character_line`; the webclient's room panel shows the
        same line in two parts, `room_text.character_parts` (NM-T17 lock
        2b, which replaced NM-T8's lock 1B). Statues of logged-out characters are
        listed under 'You see:' by get_display_things instead (WC14). Which
        characters count is decided once, in `world.room_text.room_lists`.
        "" when `room_lists=False` is passed (W5.4).
        """
        if kwargs.get(room_text.LISTS_KWARG) is False:
            return ""
        characters = room_text.room_lists(self, looker, **kwargs)["characters"]
        if not characters:
            return ""
        lines = "\n".join(room_text.character_line(c, looker, **kwargs) for c in characters)
        return f"\n{lines}"

    def get_display_things(self, looker, **kwargs):
        """
        The 'You see:' line: things, then statues (W5.4 lock 4C).

        Things are grouped and numbered as Evennia's own hook does ("an Obj,
        and two stones"); statues of logged-out characters follow after a
        plain comma, as objects rather than characters. Both lists come from
        `world.room_text.room_lists`, which the webclient's room snapshot
        reads as well. "" when `room_lists=False` is passed (W5.4).
        """
        if kwargs.get(room_text.LISTS_KWARG) is False:
            return ""
        lists = room_text.room_lists(self, looker, **kwargs)
        base = ""
        if lists["things"]:
            base = "|wYou see:|n " + iter_to_str(lists["things"], endsep=", and")
        if not lists["statues"]:
            return base
        statue_names = ", ".join(s.get_display_name(looker, **kwargs) for s in lists["statues"])
        if base:
            return f"{base}, {statue_names}"
        return f"\n|wYou see:|n {statue_names}"

    def at_object_creation(self):
        """
        Called when room is first created.

        Sets up initial room state and properties.
        """
        super().at_object_creation()

        # Set a default description if none exists
        if not self.db.desc:
            self.db.desc = "You see nothing special."

        # Initialize room message rate (for atmospheric echoes)
        # 0 = disabled (no random messages)
        if not self.db.room_message_rate:
            self.db.room_message_rate = 0

    def at_object_receive(self, moved_obj, source_location, move_type="move", **kwargs):
        """
        Lazy sweep: end what has ended here -- corpses, food, ash -- when a player
        arrives (Food Decomposition FO-T6).

        The third no-ticker trigger for corpse expiry, beside look and harvest.
        The sweep itself lives in `sweep_expired()`; this hook only
        decides *who* may trigger it. The arriving player is already in the
        room here (`move_to` sets the location before calling this hook), so
        they see the crumble line before the room description.

        Only puppeted arrivals trigger it. Item moves are excluded on purpose:
        deleting a container teleports its contents to their `home`, which
        lands here as a `move_type="teleport"` receive -- sweeping on that
        would re-enter a sweep from inside a `crumble()`. Wandering creatures,
        NPCs and dropped items would also pay the scan without anyone watching.

        Note: `move_to` wraps this hook in try/except and only logs errors, so
        a crash here never blocks the move. Tests call the hook directly for
        that reason.

        Args:
            moved_obj (Object): what arrived.
            source_location (Object or None): where it came from.
            move_type (str): passed through to the parent hook.
            **kwargs: passed through to the parent hook.
        """
        super().at_object_receive(
            moved_obj, source_location, move_type=move_type, **kwargs
        )
        # W4.2: every viewer's room list changed, whatever arrived (WC8).
        client_state.push_room_soon(self)
        # DR3 (Dangerous Rooms DR-T15): a body that walks in -- a character
        # or a creature -- makes the creatures here look about, on the next
        # reactor turn, after the arrival's own `look`. An item does not.
        # DR4 (3) (DR-T16): it is stamped first, so the last in is known.
        is_body = getattr(moved_obj, "is_body", None)
        if is_body is not None and is_body():
            creature_turn.came_in(moved_obj, self)
            creature_turn.look_about_soon(self)
        if not moved_obj.has_account:
            return
        self.sweep_expired()

    def at_object_leave(self, moved_obj, target_location, move_type="move", **kwargs):
        """
        Push the room to everyone left in it (W4.2, WC8), and let the
        creatures that fight a body walking out follow it (DR7 (1); Dangerous
        Rooms DR-T18): an exit hands its `exit_obj` (objects.py:1210), and
        `creature_turn.left` sets each pursuit's delayed call. Last, the
        body's rows in the pair's table are struck (Projectiles PJ-T13,
        PJD4 (3)), after everything here that may ask how far it stood. An
        item does not ask.

        `move_to` calls this before `moved_obj` has moved (objects.py:1290;
        the location is set at :1305), so the push is scheduled for the next
        reactor turn, when the room no longer holds it.

        Args:
            moved_obj (Object): what is leaving.
            target_location (Object): where it is going.
            move_type (str): passed through to the parent hook.
            **kwargs: passed through to the parent hook.
        """
        super().at_object_leave(
            moved_obj, target_location, move_type=move_type, **kwargs
        )
        client_state.push_room_soon(self)
        is_body = getattr(moved_obj, "is_body", None)
        if is_body is not None and is_body():
            creature_turn.left(moved_obj, self, kwargs.get("exit_obj"))
            distance.strike(moved_obj, self)

    def sweep_expired(self):
        """
        End everything in this room that has ended; the one home of the
        sweep (Food Decomposition FO-T6; FOD4, Decay DKP13).

        Whatever lies here and has both `is_expired` and `crumble()` -- a
        corpse, a food, a fire's ash -- is ended by its own `crumble()`, the
        single writer of its end. It decides nothing new: it acts only where
        `is_expired` is already true. Only the room's own contents: a food in
        a chest on the floor ends at its own next reading (OQ-FO6). A corpse
        and a fire each say their own line; the food ended here gets one line
        for the room, however much (OQ-FO5). Callers decide *when* to sweep:
        the puppeted-arrival hook above, the sweeper, and anything else that
        wants the same effect, call this method rather than copying the loop.

        Returns:
            int: how many things ended, all kinds together (a receipt for
            callers and tests; OQ-FO5, Adam, 2026-12-21).
        """
        swept = 0
        foods = 0
        # Iterate a copy: crumble() changes self.contents. Re-check each
        # candidate just before acting -- pk, then location, then expiry, in
        # that order, because is_expired raises on an already-deleted corpse.
        # `is_expired` is asked of the class, so no property runs to ask.
        for obj in list(self.contents):
            crumble = getattr(obj, "crumble", None)
            if not callable(crumble) or getattr(type(obj), "is_expired", None) is None:
                continue
            if obj.pk and obj.location == self and obj.is_expired:
                is_food = obj.is_typeclass(_FOOD, exact=False)
                if (crumble(tell=False) if is_food else crumble()):
                    swept += 1
                    foods += is_food
        if foods:
            from typeclasses.consumables import Food
            self.msg_contents(Food.ROOM_LINE)
        return swept


def _first_of(states, kind):
    """The first of `states`, alphabetically, that is of `kind`, or None.

    The chain's own order (`get_stateful_desc` reads states sorted), so a
    room with two of a kind pinned by hand reads the one its text follows.
    """
    return next((state for state in sorted(states) if state in kind), None)

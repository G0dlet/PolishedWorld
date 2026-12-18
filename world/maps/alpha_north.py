"""
alpha_north -- the grid's first map: the upland north of the Meadow (World
Grid Foundation Decomposition XG-T3; World Grid Design XG3-XG6; XGD5).

An upland someone farmed and left: a dry-stone wall with a stile where the
Meadow ends, an old field, a laid hedge, the footings of a byre, a dug
pond gone dry, a sheepfold, a holloway, a cairn on the top and a wall built
against the wind. Twelve rooms, chosen by Adam at XG-T3's STOPP 0 and
STOPP 1 (2026-12-16), checked against the Tone Guide (§5, §8).

HOW IT IS BUILT
---------------
Outside the game, as a deploy step with a backup first (XG4; the Alpha
Runbook gains the step at XG-T8):

    evennia xyzgrid add world.maps.alpha_north
    evennia xyzgrid spawn

Never with `dig` or `desc` in the game: the next spawn writes every field a
prototype states back over the room.

THE JOIN
--------
`JOIN` is the room the Meadow's hand-made exit reaches. The seed lays that
exit and the one back, named `north` and `south` (XG-T5); they are the
project's plain `Exit`, not the map's. The map draws no link south from the
join, so the seed's `south` is the only exit of that name there. The join
is on the map's bottom row, so a link south cannot be drawn without moving
every row of the map up by one -- which the tests see as prototypes that no
longer meet their nodes.

`CELL_JOIN` is the room the generated cell's join reaches (Large Surfaces
LSD12, LS-T5): Open Heath, on the top row and in the Stile's column, so
the way north runs straight through the map. The seed lays its `north`
into `knagoz_4115` and the cell room's `south` back, as it lays the
Meadow's two. The settlement's square is hedged on every side but that
one: the top row's two other rooms state `settlement` north, the
blackthorn of `world.room_refusals` seen from inside, as the cell's rooms
on the square's three other sides state it from outside.

THE PROTOTYPES
--------------
The contrib uses a room's own prototype *instead of* the wildcard
(`xymap.py`, `prototypes.get(coord, prototypes.get(("*", "*"), ...))`), so
each room names `ROOM` as its `prototype_parent`. Flattening a prototype
merges its parent's `attrs` key by key (`spawner.py` `_inherit_attrs`), so
a room states only what differs: its name, its description and its winter.

`ROOM` states every field in `world.maps.ROOM_OWN_DATA` at its default: no
room here is indoors, a haven, pinned warm or cold, a place a fight begins
close, or a place creatures spawn. Its own parent, `xyz_room`, carries the
typeclass, `typeclasses.gridrooms.GridRoom` (settings
`XYZROOM_PROTOTYPE_OVERRIDE`).

Exits have no prototypes here: every link is built from `xyz_exit`, a
`GridExit` named by its direction.

The minimap is off for every map on the class (`GridRoom.map_display`,
XG8), so `XYMAP_DATA` has no `options`.
"""

MAP = r"""
 + 0 1 2 3

 3 #-#-#
   |   |
 2 #-#-#-#
     |   |
 1 #-#-# #
     |
 0   #

 + 0 1 2 3
"""

JOIN = (1, 0)
CELL_JOIN = (1, 3)


def _attr(key, value):
    """An attribute in the form a prototype's `attrs` holds it."""
    return (key, value, None, "")


ROOM = {
    "prototype_parent": "xyz_room",
    "key": "Upland",
    "desc": "Open upland climbs under the wind.",
    "attrs": [
        _attr("is_indoor", False),
        _attr("is_haven", False),
        _attr("thermal_regime", None),
        _attr("start_distance", None),
        _attr("spawn_creatures", None),
        _attr("spawn_wait", None),
        _attr("desc_spring", ""),
        _attr("desc_summer", ""),
        _attr("desc_autumn", ""),
        _attr("desc_winter", ""),
        _attr("biome", None),
        _attr("atlas_cell", None),
        _attr("height", None),
        _attr("coast", False),
        _attr("river", None),
        _attr("refused", None),
    ],
}

PROTOTYPES = {
    ("*", "*"): ROOM,
    (1, 0): {
        "prototype_parent": ROOM,
        "key": "The Stile",
        "desc": (
            "A dry-stone wall runs across the slope, its top stones furred "
            "with lichen. Three flat stones jut from it as a stile, their "
            "edges worn hollow by feet. South of the wall the meadow grass "
            "stands tall; north of it the ground climbs."
        ),
        "attrs": [
            _attr(
                "desc_winter",
                "Snow lies banked against the wall's north face, and the wind "
                "whistles through the gaps between its stones. The stile's "
                "three steps are glazed with ice. Below, the meadow is a white "
                "sheet broken by tussocks.",
            ),
        ],
    },
    (1, 1): {
        "prototype_parent": ROOM,
        "key": "Old Field",
        "desc": (
            "Long ridges run under the grass, the ghost of furrows ploughed "
            "and left. Thistles stand thick along them. At the field's corner "
            "a pile of stones waits where someone carried what the plough "
            "turned up."
        ),
        "attrs": [
            _attr(
                "desc_winter",
                "Frost picks out the old furrows in white lines. The thistles "
                "stand dead and stiff, and the wind hisses through them. Snow "
                "has drifted against the stone pile at the corner.",
            ),
        ],
    },
    (0, 1): {
        "prototype_parent": ROOM,
        "key": "Thorn Hedge",
        "desc": (
            "A hedge of blackthorn runs along the field's west side, grown "
            "wild and twice the height of a man. In places the stems are bent "
            "low and woven, where someone laid it long ago. Wool snags on the "
            "lower thorns."
        ),
        "attrs": [
            _attr(
                "desc_winter",
                "The bare blackthorn is a tangle of black spines against the "
                "snow. Small birds huddle deep inside it, out of the wind. "
                "Tufts of old wool hang frozen on the lower thorns.",
            ),
        ],
    },
    (2, 1): {
        "prototype_parent": ROOM,
        "key": "Fallen Byre",
        "desc": (
            "The footings of a long byre lie in the grass, a single course of "
            "stone in the shape of a room. Rank grass grows where the floor "
            "was, greener than the field around it. A doorstone at one end is "
            "worn into a shallow dip."
        ),
        "attrs": [
            _attr(
                "desc_winter",
                "Snow fills the byre's footings level with their stones, so "
                "that only the doorstone shows. The wind comes over the field "
                "unbroken. Nothing stands here that would stop it.",
            ),
        ],
    },
    (3, 1): {
        "prototype_parent": ROOM,
        "key": "Dry Pond",
        "desc": (
            "A round hollow has been dug into the slope. Whatever water it "
            "held is gone; cracked mud and a ring of brown reeds mark where it "
            "stood. Hoofprints, old and baked hard, crowd the near edge."
        ),
        "attrs": [
            _attr(
                "desc_winter",
                "Snow fills the hollow in a smooth, shallow bowl. Dead reeds "
                "stick up through it at the rim and rattle when the wind "
                "catches them. No track crosses it.",
            ),
        ],
    },
    (1, 2): {
        "prototype_parent": ROOM,
        "key": "Sheepfold",
        "desc": (
            "A round fold of stacked stone stands waist-high, gapped where "
            "stones have fallen. Its gate is a hurdle of woven hazel, rotted "
            "grey. Inside, a sheep's skull lies in the grass, picked clean."
        ),
        "attrs": [
            _attr(
                "desc_winter",
                "Snow drifts in through the fold's gaps and piles against the "
                "leeward wall. The rotted hurdle sags under a cap of ice. In "
                "the lee of the stones the wind drops; the cold does not.",
            ),
        ],
    },
    (0, 2): {
        "prototype_parent": ROOM,
        "key": "Bracken Slope",
        "desc": (
            "Dead bracken lies in rust-brown drifts down the slope, with green "
            "fronds pushing up through it. It smells of damp and leaf mould. "
            "Narrow runs thread through it, too low for anything on two legs."
        ),
        "attrs": [
            _attr(
                "desc_winter",
                "The bracken is flattened under snow, its tips poking through "
                "in brown hooks. Runs cut through the drifts, too low for "
                "anything on two legs. The slope falls away towards the hedge.",
            ),
        ],
    },
    (2, 2): {
        "prototype_parent": ROOM,
        "key": "Birch Stand",
        "desc": (
            "A stand of birches leans away from the wind, their white bark "
            "peeling in papery curls. The ground beneath is soft with fallen "
            "leaves. An arrow cut into the largest trunk points north, scarred "
            "over with age."
        ),
        "attrs": [
            _attr(
                "desc_winter",
                "The birches stand bare and silver, creaking where they rub "
                "together. Snow lies thin beneath them, blown off before it can "
                "settle. The old arrow on the largest trunk is rimmed with "
                "frost.",
            ),
        ],
    },
    (3, 2): {
        "prototype_parent": ROOM,
        "key": "Holloway",
        "desc": (
            "A track sinks between banks higher than a man's head, worn down "
            "by carts and hooves over many years. Roots hang from its walls. "
            "A dry channel runs down its middle where rain has cut it."
        ),
        "attrs": [
            _attr(
                "desc_winter",
                "Snow has drifted deep between the holloway's banks, "
                "untrodden. Icicles hang from the roots in its walls. The wind "
                "passes overhead and does not come down.",
            ),
        ],
    },
    (0, 3): {
        "prototype_parent": ROOM,
        "key": "Cairn",
        "desc": (
            "A heap of grey stones stands on the hilltop, each one carried up "
            "by hand. The top stone is flat and set with care. Below lie the "
            "meadow, the temple roof and the dark line of the woods."
        ),
        "attrs": [
            _attr(
                "desc_winter",
                "Wind tears across the hilltop, and the cairn is plastered "
                "white on its windward side. The flat top stone is swept bare. "
                "Below, the land is one colour but for the dark line of the "
                "woods.",
            ),
            _attr("refused", {"north": "settlement"}),
        ],
    },
    (1, 3): {
        "prototype_parent": ROOM,
        "key": "Open Heath",
        "desc": (
            "Heather and coarse grass cover the top of the rise, low and wiry. "
            "The wind does not stop here; it hums in the grass and tugs at "
            "anything loose. Larks rise from the ground and hang singing above "
            "it."
        ),
        "attrs": [
            _attr(
                "desc_winter",
                "The heath is white under a white sky, and the wind drives "
                "powder snow across it in low, hissing sheets. Here and there a "
                "dark stem of heather shows through. There is no shelter to be "
                "seen.",
            ),
        ],
    },
    (2, 3): {
        "prototype_parent": ROOM,
        "key": "Shepherd's Lee",
        "desc": (
            "A curved wall of piled stone stands with its back to the north "
            "wind, long enough for one man to lie behind. Inside its curve is "
            "a ring of fire-blackened stones, the ash in it washed to grey "
            "paste. A cracked clay cup sits wedged in a gap of the wall."
        ),
        "attrs": [
            _attr(
                "desc_winter",
                "Snow has drifted over the top of the curved wall, but inside "
                "its curve the ground is almost bare. The old fire ring is a "
                "hollow of frozen ash. The wind goes over the stones, loud, and "
                "does not reach the ground behind them.",
            ),
            _attr("refused", {"north": "settlement"}),
        ],
    },
}

XYMAP_DATA = {
    "zcoord": "alpha_north",
    "map": MAP,
    "prototypes": PROTOTYPES,
}

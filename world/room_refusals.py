"""
world/room_refusals.py
======================

What a room says when a step is taken where it has no exit (Large Surfaces
Decomposition LSD7, Task LS-T3; Atlas QP22: never an invisible wall).

Why this exists
---------------
Where a generated room's neighbour is the sea or land not yet open, no exit
is drawn. The room states instead, in its own data, the kind of thing in
the way for each such direction -- its `refused` Attribute,
`{"west": "wetland", "south": "sea"}` (`world.maps.ROOM_OWN_DATA`) -- and
the four direction commands (`commands/direction_commands.py`) answer with
that kind's words. The words live here, once, and are looked up at each
step, so a changed word is a `reload` and not a spawn of every room that
faces the sea (as the fragment library's are, BF1).

Ownership
---------
This module owns words and nothing else. Which kind a room states is the
generator's (`tools/atlas_maps.py`, `CellPlan.refused`, written into the
map at LS-T4); which variant a place reads is `world.room_layers.variant_for`'s,
called by the commands. Pure data: no import of the game, no side effects.

The kinds
---------
A kind is `"sea"`, `"settlement"` (the square left out of cell 4115 for the
hand-drawn rooms, LSD12) or a key `tools.atlas_import.BIOME_KEYS` gives a
cell: the neighbouring closed cell's biome, and so never `shore`.
`tests/test_room_refusals.py` holds that every key here is one of those and
that every kind a map in `world.seed_data.GRID_MAPS` states has words.

A kind with no words here is not an error at the step: the command says
`PLAIN` instead, so a key written into a map before its words never
raises in front of a player. The form test above is what keeps that from
reaching a deploy.

The form of the words
---------------------
`WORDS` maps a kind to a tuple of variants, as one state of a fragment
layer is. The place, the direction and the text choose the variant
(`variant_for(place, "refused", direction, variants)`), so a long coast
does not repeat one line at every room, and one room may answer west and
south differently, while each room answers alike every time.

The rules are the fragment library's (`world/room_fragments.py`): every
variant is one sentence, a capital first and one `.`, `!` or `?` at the
end and none before it; no `$`, `|` or `{`; the Tone Guide's §5. A refusal
describes the thing in the way, not the viewer, and leaves the reason in
the land (QP22): no game words, and nothing promised that does not exist
yet -- no boat is named while there are none.

`PLAIN` is for a room that states no reason for the direction (a
hand-drawn room's wall, a grid room where the map draws no link) and for a
kind with no words. `{direction}` is the command's key, `north`, `south`,
`east` or `west`.
"""

# kind -> variants. Chosen by Adam at LS-T3's STOPP 0 (2026-12-18), checked
# against the Tone Guide (§5, §8).
WORDS = {
    # A step off the coast (LSD5): 152 rooms on the peninsula face it.
    "sea": (
        "The shore ends in cold, heaving water too deep to wade.",
        "Waves break white over the rocks, and the sea beyond is deep and cold.",
        "The shingle shelves steeply, and a pace out the sea is over a man's head.",
    ),
    # The bog on the peninsula's land side, the first milestone (QQ4, QP23).
    "wetland": (
        "The ground gives way to black water and sedge, and no path leads into the bog.",
        "Each step sinks deeper into the moss until the bog sucks at the knee.",
        "Brown water lies between the tussocks, and the ground will not bear a man's weight.",
    ),
    # The square of the hand-drawn rooms (LSD12), until a join is drawn on
    # that side. A laid hedge, as `alpha_north`'s upland has.
    "settlement": (
        "A steep bank rises across the way, its crest a tangle of blackthorn.",
        "Blackthorn grows thick along an old ditch here, and there is no gap in it.",
        "A laid hedge of blackthorn runs across the way, too thick to push through.",
    ),
    # A forest cell not yet open: on the home machine while 4115 stands
    # alone (LSD16 (e)), and wherever open land later meets closed forest.
    "forest": (
        "Fallen trunks lie heaped in bramble, and no path leads through them.",
        "The undergrowth closes into a wall of holly and bramble.",
        "An old track runs on a few paces and is lost under scrub.",
    ),
}

PLAIN = "There is no way {direction} from here."

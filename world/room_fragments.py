"""
world/room_fragments.py
=======================

The biome fragment library's words: what a room with a `biome` key reads,
layer by layer, when someone looks (Biome Fragments Design BF1, BF5).

Why this exists
---------------
A generated room states a few facts about its place -- a biome key, whether
it lies on a coast, a river's grade -- and nothing else (BF9). The words
for those facts live here, once, and are looked up at each look, so a
changed word is a `reload` and not a spawn of thousands of rooms (BF1).
The same shape as `world/material_registry.py`: one module owns the
vocabulary, and the generators read it and never write it.

Ownership
---------
This module owns words and nothing else (BF5, BF11). Which variant a place
reads and how the layers are laid in order is `world/room_layers.py`'s
(Biome Fragments Decomposition BFD8); what grows where is a module of its
own (BF11). Pure data: no import of the game, no side effects.

The form of a key's words
-------------------------
`FRAGMENTS` maps a key of `BIOME_KEYS` to five layers:

    "base":    (variant, ...)                      the biome's own text
    "season":  {season: (variant, ...), ...}       Room.seasons_per_year
    "time":    {time_of_day: (variant, ...), ...}  gametime_utils.TIMES_OF_DAY
    "weather": {state: (variant, ...), ...}        weather.WEATHER_STATES but clear
    "facts":   {fact: (variant, ...), ...}         "coast" and each of RIVER_GRADES

Every layer but `base` is one level deep, state to variants; `facts` too,
keyed by "coast" and by the river's grade itself (STOPP 0, 2026-12-18), so
the chooser and the composition read every layer the same way. Variants are
tuples, since the module is shared by every player in the process and a
tuple cannot be changed by mistake.

A key that has any words has all of them (BFD9): a key is added here only
when its whole form is written. `tests/test_room_fragments.py` holds the
form, and that every key a room states on a map in
`world.seed_data.GRID_MAPS` is written (BF3).

Rules for whoever writes the words
----------------------------------
- Every variant is one sentence (BF8): a capital first, one `.`, `!` or `?`
  at the end and none before it. A semicolon is allowed.
- A time-of-day line never names the sun, the moon, the stars or the sky
  (BF8): the layers are chosen apart, and a night line with stars would
  shine through the fog. The weather line owns the sky.
- No `$`, `|` or `{`: a line is sent as written, never through the
  funcparser (BF6), and those are markup to the game.
- `docs/PolishedWorld_Tone_Guide.md` §5: what a cold, tired person would
  notice, the senses before sight, few adjectives.
- A variant's text is part of its score (BF7): mending a typo moves the
  rooms that read it as if one variant were taken away and one added.
"""

# The ten keys, from the generator's twelve land biomes (BF2). A
# hand-drawn room may need one the atlas never gives (`meadow`); it is
# added here when a map needs it, not before.
BIOME_KEYS = (
    "forest",
    "jungle",
    "taiga",
    "grassland",
    "savanna",
    "wetland",
    "tundra",
    "ice",
    "desert",
    "barrens",
)

# A room's `river` fact: None, or one of these (BF9). Where the generator's
# flux divides them is OQ-BF2.
RIVER_GRADES = ("brook", "stream", "river")

# key -> its five layers (the form above). Words are written when land of
# the key's kind is to be opened (BF3): `forest` first (BF-T2).
#
# Within a key the layers stand in the order a room reads them -- base,
# facts, season, time, weather (BF6) -- and the states in their source's
# order. Each variant is one line with no string split across lines, so a
# mended word is one line of diff (and moves its rooms, BF7).
FRAGMENTS = {
    # The peninsula's temperate deciduous and rain forest, on low ground by
    # the sea (Atlas QQ4). Five variants to a state at BF-T2's STOPP 0; ten,
    # then twenty, on 2026-12-19 (OQ-BF8, after LS-T5's walk): along every row
    # and column of `knagoz_4115`, in every season, time and weather, 43% of a
    # room's lines had stood in one of the three rooms before it, 23% with ten
    # and 13% with twenty. Each step's variants follow the last's, so a room
    # an older variant still wins reads as before (BF7). Each layer keeps to
    # words of its own -- the base the trunks and the moss, the facts the
    # water, the season the ground and the smell, the time the light and the
    # birds, the weather the branches -- so no two lines of one text share a
    # word that carries meaning.
    "forest": {
        "base": (
            "Old oaks keep far apart, moss furring their trunks to the height of a man.",
            "Holly crowds between the ash trunks, stiff and prickly.",
            "A toppled trunk sprawls sunk in moss, its heart rotted to red powder.",
            "An axe-cut stump squats among the oaks, its face split and silvered with age.",
            "Ivy wraps the ash trunks in hairy cables as stout as a wrist.",
            "Coppiced ash stools sprout rings of slender poles here and there.",
            "A lone yew broods among the oaks, its shade kept clear of every other plant.",
            "A huge oak has split down its length, and a man could shelter in the gap.",
            "A boulder sits buried to its brow, mossed over to the crown.",
            "A sunken ring of cinders marks where charcoal was once burned.",
            "A pollarded oak squats, lopped long ago above a man's reach.",
            "A hawthorn grows bent out of a split boulder.",
            "Two oaks have fused at the base into one twisted bole.",
            "A beech stands among the oaks, its trunk scarred with old initials.",
            "Butcher's broom bristles in spiny tufts around every oak.",
            "An ancient boundary ditch, mossed over, divides the oaks here.",
            "Ivy smothers a ruined drystone dyke here.",
            "A stag-headed oak bears a crown of leafless antler-tines.",
            "An old blaze notched into one trunk shows a way someone once kept.",
            "Beard lichen dangles from the oaks.",
        ),
        "facts": {
            "coast": (
                "A tang of salt and kelp drifts in from the shore nearby.",
                "The slow wash of the sea on shingle is never out of hearing.",
                "The soil is sandy here, and every bush leans inland from the sea.",
                "Driftwood lies bleached among the roots, carried up by some winter gale.",
                "A line of dried wrack shows how far the last storm tide reached.",
                "Sand has blown in and lies drifted against every hummock.",
                "A scrap of net is snagged on a bramble, blown up from the shore.",
                "Broken mussels are strewn about, where gulls have dropped them.",
                "Every bush facing the sea is stripped raw by salt.",
                "A trodden way leads down toward the water, worn by someone hauling weed.",
                "Spiky marram binds the sand toward the shore.",
                "A crab lies upturned, its insides pecked out.",
                "Surf booms against rocks not far off.",
                "A rime of salt coats every stone here.",
                "A skiff lies keel-up and abandoned, its hull stove in.",
                "Sand gives under the boots here.",
                "Someone has driven stakes into the bank as a stair down to the beach.",
                "A heap of storm-cast weed reeks of the sea.",
                "A ship's spar lies bedded in sand, its bolts rusted through.",
                "Spray carries this far when the sea is up.",
            ),
            "brook": (
                "A brook runs over stones between ferny banks, narrow enough to step across.",
                "Water trickles close by, a brook hidden under tangled roots.",
                "A brook chatters over its stony bed.",
                "A brook spreads out among the roots here into a sodden patch.",
                "A slab of stone laid across a brook serves as a footbridge, green with slime.",
                "A brook ripples over a bed of pebbles, every one of them visible.",
                "A brook has worn a little gully here, its sides raw clay.",
                "Watercress chokes a brook here, and the water under it is nearly still.",
                "Water bubbles up from under a rock here and runs off as a brook.",
                "Someone has laid stones across a brook here to make a spot for dipping a pot.",
                "A brook spills over a lip of stone with a steady trickle.",
                "A brook has dug in under its own bank here.",
                "A brook sinks under a heap of stones and reappears further down.",
                "A brook runs orange here over a bed of rusty stones.",
                "Two brooks meet here and run on as one.",
                "Somebody has dug a channel to lead a brook aside, perhaps for a mill that was never built.",
                "A brook burbles through a culvert of rough stones.",
                "A brook's edges are trodden into a muddy wallow where animals drink.",
                "A brook oozes through a bed of sphagnum, scarcely flowing.",
                "A brook gurgles somewhere under a slab.",
            ),
            "stream": (
                "A stream runs between steep banks, loud over its stones.",
                "Stepping stones cross a stream here, set by hand and worn smooth on top.",
                "A stream cuts through here, quick and stained with peat.",
                "Alder leans over a stream, its roots in the water.",
                "A stream spills over a rock ledge into a churning basin.",
                "A stream runs fast and cloudy, with dirty foam spinning in its slack corners.",
                "An alder lies across a stream as a bridge, its top worn smooth by boots.",
                "A stream tumbles down a stair of rocks, and spray drifts over it.",
                "A stream slows in a broad bend here, over a bed of silt.",
                "A ford crosses a stream here, its gravel churned by hooves.",
                "A stream runs at the bottom of a narrow gorge, its sides oozing.",
                "A stream curls around a spit of shingle.",
                "A stone footbridge arches over a stream, its parapet long gone.",
                "A stream's clamour is all there is to hear here.",
                "Trout flicker in a stream here, too quick to see.",
                "A sluice gate on a stream stands jammed, its timbers slimy.",
                "A stream has eaten into one bank until a willow leans out over it.",
                "A stream races between big stones, frothing.",
                "A jam of washed-down timber blocks part of a stream here.",
                "A stream grinds its pebbles along with a gritty clicking.",
            ),
            "river": (
                "A river glides past below the bank, broad and slow.",
                "The river's steady rush runs under every other sound.",
                "The bank is undercut here, and a river tugs at its crumbling edge.",
                "A river runs wide and fast below the bank, its eddies curling.",
                "A punt lies hauled up on the river bank, its planks sprung.",
                "A river rolls past, carrying a whole uprooted willow on its back.",
                "Reeds wall off a river's edge here, their tops nodding.",
                "A river spreads into a shallow here, and gravel bars show through.",
                "A broken weir of staked wattle crosses a river here, mostly washed away.",
                "A river runs wide here, its far bank lined with alder.",
                "A heron waits motionless at a river's edge.",
                "A river's floods have left flotsam caught high in the alders.",
                "A frayed rope slung across a river once guided a ferry.",
                "An otter's slide is worn down the bank into the water.",
                "A river curls into a backwater skinned with scum.",
                "A river's far side is hidden behind a screen of willows.",
                "A river's slack bend is a beach of rounded cobbles.",
                "A roofless mill waits beside a river, its wheel long gone.",
                "Long weed sways in a river's current.",
                "A river narrows here and roars between two rocks.",
            ),
        },
        "season": {
            "spring": (
                "The air smells of wild garlic and wet earth.",
                "New bracken stands knee-high, tender and springy.",
                "The scent of bluebells is sweet on the air.",
                "Last year's leaves lie matted and damp underfoot, new shoots pushing through.",
                "Frogs croak from a wet hollow within earshot.",
                "Catkins hang from the hazel, and their pollen dusts anything that brushes them.",
                "Primroses push up wherever there is room.",
                "The thaw's mud sucks at every footfall.",
                "Fresh spoil has been thrown out of a burrow mouth overnight.",
                "Sticky buds are bursting on every bough, and they smell of resin.",
                "Anemones carpet the earth.",
                "A cuckoo repeats itself tirelessly from far off.",
                "The thaw has left everything waterlogged.",
                "Young nettle tops are up, tender enough to eat.",
                "Violets hide under last year's bracken.",
                "Blackthorn is in flower, white and bitter-scented.",
                "A birch has been wounded and weeps sap.",
                "Toads crawl by in ones and twos, all going one way.",
                "Ferns are unrolling, their tips still coiled tight.",
                "Lords-and-ladies unfurl their cowled leaves.",
            ),
            "summer": (
                "The canopy is thick overhead, and the air beneath it smells of sap.",
                "Bracken stands waist-high, thick and rank-smelling.",
                "Midges dance in clouds wherever the air is still.",
                "Nettles fill every open place, ready to sting.",
                "Honeysuckle climbs through the hazel, its scent sweet on the air.",
                "Foxgloves stand tall in the clearings, bell above bell.",
                "Horseflies circle and land, and their bite draws blood.",
                "The earth is baked to a crust, and dead stalks crackle underfoot.",
                "Wild strawberries hide in the grass, sweet and no bigger than a fingertip.",
                "The air is close and muggy, and sweat comes easily.",
                "Elderflower blooms in creamy plates with a musty scent.",
                "Grass seed gets into every sock.",
                "Everything off the paths stands chest-high.",
                "Ants file in a column toward their mound.",
                "Wild roses scramble pink through the hazel.",
                "Dust puffs up underfoot.",
                "Seed stalks brush the knees.",
                "Bilberries ripen dusky blue underfoot.",
                "Grass wilting in the heat smells like hay.",
                "A hornet blunders by, droning deep.",
            ),
            "autumn": (
                "Fallen leaves lie deep and loose, and the air smells of rot and fungus.",
                "Acorns crack underfoot among the fallen leaves.",
                "The bracken has turned brown and brittle and rattles when brushed.",
                "Bracket fungus juts in shelves from the dead limbs, cold and damp.",
                "What leaves still hang overhead have turned and rattle at every gust.",
                "Empty hazelnut shells are everywhere, each one gnawed through.",
                "Blackberries sag overripe on their canes, and wasps crawl over them.",
                "Toadstools have come up overnight in a crooked row, scarlet flecked with white.",
                "Windfall apples rot sour in the grass.",
                "Spiders have strung webs between every pair of stems.",
                "Rose hips glow scarlet among the thorns.",
                "Somebody has a bonfire of leaves going far off, by the smell.",
                "Puffballs burst in brown clouds at a touch.",
                "Sloes bloom dusky on the blackthorn.",
                "The last wasps crawl sluggish and dazed.",
                "Leaf mould gives a little under every footfall.",
                "Everything smells of mushrooms and decay.",
                "Thistledown floats loose on the air.",
                "Wild clematis has gone to fluffy seed over the hazel.",
                "A rotten log has put up a crop of honey fungus.",
            ),
            "winter": (
                "Frozen leaf litter crunches underfoot, and the cold stings the nose.",
                "Bare boughs knock together overhead at every breath of wind.",
                "Frost has stiffened every dead stem, and they break at a touch.",
                "The air is bitter, and every breath smokes in it.",
                "Ice crusts the puddles like glass and cracks underfoot.",
                "Rabbit tracks stitch across the frozen crust.",
                "The cold works in through every seam and numbs the fingers.",
                "Icicles fringe every overhang, some as long as an arm.",
                "The earth is frozen to iron and jars at every footfall.",
                "The air smells of nothing at all, scoured clean by frost.",
                "Hoarfrost whitens every stalk.",
                "Dead bracken is matted down.",
                "Breath freezes into frost on the scarf.",
                "Every rut is frozen solid.",
                "The frost bites at the cheeks and ears.",
                "Mistletoe balls stud the highest boughs.",
                "The stillness is so deep that each heartbeat thuds in the ears.",
                "Bracket fungus has frozen as hard as horn.",
                "Rabbits have chewed a sapling to the pith.",
                "Toes lose all feeling before long.",
            ),
        },
        "time": {
            "night": (
                "Night has come, and only the nearest shapes can be made out.",
                "Somewhere an owl calls, and something small stirs in the undergrowth.",
                "A fox barks once, somewhere off in the dark.",
                "It is fully dark now, and each small rustle seems nearer than it is.",
                "It is pitch black, with no shape left to make out.",
                "A vixen screams once, close by.",
                "The dark is complete, and every footing must be felt for.",
                "Claws scrabble somewhere up above, and then go quiet.",
                "A tawny owl answers another, farther off.",
                "Eyes shine briefly, low down, and are gone.",
                "The darkness under the trees is total.",
                "Somewhere a roosting bird shifts its feathers.",
                "The dark presses in close from every quarter.",
                "Something passes, just out of reach.",
                "Tiny paws scurry by in the black.",
                "There is no telling which way is which.",
                "A vole squeaks once, shrill, and then not again.",
                "The hours drag, and nothing counts them out.",
                "Somewhere a fox yaps, far off and thin.",
                "Midnight is long past, and everything waits.",
            ),
            "dawn": (
                "A thin grey light seeps in, and the first bird starts up.",
                "The dark thins to grey, and shapes come out of it one by one.",
                "A robin sings in the half-light, early and alone.",
                "The first light comes on without colour.",
                "A wood pigeon starts up its five-note call, over and over.",
                "A blackbird is first to start, and the others follow one by one.",
                "Outlines come back one at a time out of the murk.",
                "The chorus builds until there is no single song to pick out.",
                "A wren pipes up, startlingly big-voiced.",
                "The chill is sharpest now, just before the light comes.",
                "A pheasant crows harshly from its roost.",
                "The darkness leaks away little by little.",
                "One bird answers another, then a third.",
                "The nearest trees take shape first.",
                "A crow caws hoarsely, waking the rest.",
                "Everything waits for the light.",
                "Wings clatter as a pigeon quits its roost.",
                "The owls have gone silent, and the day birds take over.",
                "The first tint of colour comes back.",
                "A dunnock warbles from low cover.",
            ),
            "morning": (
                "Birds call back and forth in the undergrowth as the light strengthens.",
                "The light is still weak, and a wren ticks from somewhere low.",
                "A woodpecker drums somewhere, patient and unhurried.",
                "The morning light is pale and still gathering.",
                "A jay screeches an alarm, and the smaller birds go quiet.",
                "The light firms, and the shadows shorten.",
                "A flock of tits moves through the scrub, calling thinly.",
                "A thrush is smashing a snail somewhere close.",
                "The night's chill eases off as the light strengthens.",
                "Two crows quarrel over something they have found.",
                "Birds dart back and forth, feeding.",
                "The light gains a little warmth.",
                "A chaffinch sings the same short song again and again.",
                "A great tit calls its two notes without a pause.",
                "Shadows are long still, and slant across everything.",
                "The day has fairly begun.",
                "A nuthatch hammers at a crevice.",
                "The light pierces every thicket now.",
                "A squirrel bounds from cover to cover.",
                "The birdsong is at its busiest.",
            ),
            "day": (
                "It is full day, and the light is as good as it gets in here.",
                "The birds that sang in the morning are mostly quiet now.",
                "A buzzard mews somewhere up above, out of sight.",
                "It is the middle of the day, and little stirs.",
                "The day is well on, and the light no longer changes.",
                "The light is at its fullest, and every shape is plain.",
                "A woodpecker laughs from somewhere off, and is answered.",
                "Little moves at this hour but the odd bird in the undergrowth.",
                "Even the thickets are lit through at this hour.",
                "A cock pheasant crows twice, off in the distance.",
                "Noon is near, and the light is plain.",
                "A raven passes over, calling gruffly.",
                "Everything seems to doze.",
                "A treecreeper spirals up a tree, mouse-quiet.",
                "Every shape is crisp and near.",
                "The day is at its warmest.",
                "A sparrowhawk dashes past, scattering the smaller birds.",
                "Birdsong has dwindled to an odd note here and there.",
                "One can see a fair way in among the trees now.",
                "A magpie clacks harshly somewhere near.",
            ),
            "afternoon": (
                "Now and then a stick snaps somewhere off in the undergrowth.",
                "The light holds, flat and even.",
                "A squirrel scolds from somewhere above.",
                "The light has begun, very slightly, to tire.",
                "A pigeon claps up out of cover somewhere.",
                "The shadows lengthen a little, though it is far from evening.",
                "A wren scolds from inside a tangle.",
                "The light slants in low now, warmer than before.",
                "Somewhere wood creaks, with no cause that can be seen.",
                "A blackbird rummages noisily, like something much larger.",
                "The light has begun to mellow.",
                "A wood pigeon croons lazily.",
                "The day is past its best.",
                "A goldcrest's tiny voice can just be made out.",
                "Shadows have shifted since noon.",
                "Everything has gone drowsy.",
                "A song thrush starts up again after a long silence.",
                "The light has a tired look now.",
                "A woodpecker drums briefly and is silent.",
                "There is still a good while of light left.",
            ),
            "evening": (
                "Evening comes on, and a blackbird scolds from low in the undergrowth.",
                "It cools toward evening, and the birds settle.",
                "The light is softer now, and the birdsong thins.",
                "A tawny owl tries an early call and goes silent.",
                "Rooks can be heard passing over, on their way to roost.",
                "The light yellows, and the shadows stretch long.",
                "A song thrush sings each phrase twice over.",
                "The last calls of the day seem nearer than they are.",
                "A pheasant clatters up to roost, complaining.",
                "The colours flatten, and the far trees merge into one.",
                "The shadows run into one another.",
                "A robin sings on, the last bird still at it.",
                "Every minute is cooler than the last.",
                "Somewhere the owls are waking.",
                "The light is draining from below first.",
                "Jackdaws bicker as they make for the roost.",
                "The day's warmth ebbs away.",
                "A wren gives one last scolding.",
                "Everything is greying.",
                "It is the hour to be thinking of a fire and a roof.",
            ),
            "dusk": (
                "The light is nearly gone, and every shape blurs into the next.",
                "Something rustles in the undergrowth as the light fails.",
                "The birds go quiet one by one.",
                "Grey fades toward black, and colour has already drained away.",
                "Something heavy moves off, unhurried, into the half-dark.",
                "A woodcock flies over, grunting, just above the trees.",
                "What light is left lingers only where the cover is thinnest.",
                "Something snuffles close by, unbothered by company.",
                "A chill rises from below as the light goes.",
                "It is too dark now to tell one tree from another.",
                "The last song ends.",
                "Every shape swims in the gloom.",
                "A shape slips between the trees and is gone.",
                "A tawny owl begins in earnest.",
                "Only the palest shapes can still be seen.",
                "Footing needs care now.",
                "A blackbird's alarm chinks on and on.",
                "Darkness wells up under the trees.",
                "The night creatures begin to stir.",
                "Grey has taken everything.",
            ),
        },
        "weather": {
            "raining": (
                "Rain patters through the branches and drips from every twig.",
                "Rain falls steadily, and the ground grows soft and slick.",
                "A fine rain sifts down, barely more than a mist.",
                "Rain hisses down hard and sheets off every surface.",
                "Rain has soaked the litter through, and it gives like a sponge.",
                "Fat drops collect on the branches and let go in splats.",
                "The rain gets in at every collar and cuff.",
                "Rain beats down, drowning out every other noise.",
                "A drizzle slackens and returns, never quite giving up.",
                "The rain has slackened, but the branches still shed it in showers.",
                "Rain soaks through to the skin before long.",
                "A downpour thunders down.",
                "Drips patter from every branch.",
                "Squalls of rain sweep through.",
                "Little runnels form on every incline.",
                "Rain beats on hood and back.",
                "Every surface glistens.",
                "The rain shows no sign of letting up.",
                "Rain drives in at an angle.",
                "Each foothold is slippery now.",
            ),
            "snowing": (
                "Snow sifts down between the branches and fills the hollows.",
                "Wet snow catches on the branches and slides off in clumps.",
                "Snow falls thick and straight down, settling on every surface.",
                "Fine, dry snow hisses down through the branches.",
                "Snow drives in sideways and piles against one side of everything.",
                "Snow loads the branches until they bow and shed it.",
                "Snow muffles everything to a hush.",
                "Flakes rest on the sleeves and stay unmelted.",
                "Snow is burying every trace of passage.",
                "Snow comes down in big flakes, wandering as they fall.",
                "Snow piles up on hood and back.",
                "Snow softens every hump.",
                "Somewhere an overloaded branch groans.",
                "Snow needles every uncovered inch of skin.",
                "The snowfall only worsens.",
                "Snow cakes on the soles at each stride.",
                "Snow packs against every obstacle.",
                "Snow falls without a whisper.",
                "Every twig wears a ridge of snow.",
                "Snow whirls between the branches.",
            ),
            "foggy": (
                "Fog creeps in, and everything beyond a few paces is lost in it.",
                "Fog drips from the branches and dulls each noise to a murmur.",
                "Fog beads on every cobweb and strings them with drops.",
                "Fog pools in the dips and lifts from them by degrees.",
                "The fog clings clammy to every surface.",
                "Fog swallows every noise and gives back none.",
                "Fog beads on the eyelashes and the knuckles.",
                "Things loom up out of the fog and vanish a pace later.",
                "The fog parts for a moment, then closes in again.",
                "The fog tastes faintly of smoke from somewhere unseen.",
                "Fog blots out everything past a few strides.",
                "Fog slides between the branches in sheets.",
                "In the fog every hump could be a crouching figure.",
                "Fog makes everything dank.",
                "In the fog, noises have no direction.",
                "The fog is dense as wool.",
                "Fog creeps into every layer of clothing.",
                "The fog swirls this way and that.",
                "Shreds of fog loiter in every dip.",
                "The fog shrinks the world to a few paces.",
            ),
        },
    },
}

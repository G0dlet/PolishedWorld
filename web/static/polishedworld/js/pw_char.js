/*
 * PolishedWorld webclient: the character panel (webclient decomposition
 * W5.1).
 *
 * Shows the `char` snapshot (world/client_state.py char_snapshot): the
 * name, health as numbers and its own description, the encumbrance line,
 * the silhouette (WC12) with its seven zones coloured by wound level
 * (Character Panel CL-T5a), the table of the seven hit locations (CL-T4),
 * and under it the key, with the wounds said in the figure's alt (CL-T5b),
 * and a location's state in words of its own, on its row and as a chip
 * (CL-T6), and Hero Points as a row of their own (CL-T7). The rest of
 * Legend's combat state is the slice's later tasks (CL-T8 on).
 *
 * Not an Evennia plugin: it registers a renderer with pw_state.on("char")
 * and never with Evennia's plugin handler (tests/test_webclient_template.py
 * TestCharScript), so it only has to load after pw_state.js. pw_state calls
 * the renderer only when the snapshot changed, and at once if one arrived
 * before this script ran (W4.3 locks 2 and 3).
 *
 * Locked at W5.1's STOPP 0 (Adam took every recommendation):
 *   1A  The markup is static in webclient.html; this file only writes text
 *       and attributes into it, never markup (Rev 5 (d)).
 *   2A  One file per panel. charView() turns a snapshot into the words the
 *       panel shows, and is what tests/js/test_pw_char.js tests in Node; the
 *       writer below it only copies those words into the page.
 *   3C  The bar is a span hidden from screen readers. The text beside it
 *       says everything it shows (WC14), and one colour means no second
 *       copy of the description thresholds lives here. Its width comes from
 *       pw_gauge.js, the rule every panel shares (W5.2, lock 2B).
 *   4   Numbers and description as `status` prints them, without the
 *       percentage (the snapshot has none; computing it here would copy
 *       trait.percent()'s formatting). No health trait: the row is hidden.
 *   5A  The encumbrance line is `inventory`'s, word for word: "(overloaded)"
 *       for both bands above free, since no text names the ceiling (WC1).
 *   6   The figure's alt says the name and the state in words.
 *
 * Locked at CL-T4's STOPP 0 (Adam took every recommendation):
 *   B   The table's words for a Serious and a Major Wound are mapped here
 *       from the entry's `level`; LEVEL_WORDS is held to world/wounds.py's
 *       by tests/test_webclient_template.py TestCharScript, as DOMAINS is
 *       held to the server's. Minor and intact have no word: the Hit Points
 *       say it, as in `status` (wounds.report).
 *   OQ-CL5  The table stands under the figure at every width: beside it a
 *       row has 96 px in the 17rem column and 144 in the drawer.
 * The rows are the page's seven slots, filled in the snapshot's order, so
 * the script never needs to know a body's locations (CLD3 (1)). A snapshot
 * with no `locations`, or an empty list (a body that cannot be read), hides
 * the table: an empty list is true in JavaScript, so its length is asked.
 *
 * Locked at CL-T5's STOPP 0 (Adam took every recommendation; the task is
 * split, and CL-T5a is the zones and their colour):
 *   3   The zones are a list of their own, view.zones, each the entry's key
 *       and level; the writer puts the level in the zone's data-level and
 *       the stylesheet colours by it. The table's rows stay text.
 *   4   A zone is found by its entry's key, not by its place: the page
 *       holds the seven zones, since each mask is named by a key, and this
 *       file holds none of them. Every zone is cleared first, so a zone
 *       the snapshot does not name shows nothing rather than an old level,
 *       and a key the page has no zone for is skipped.
 *
 * Locked at CL-T5b's STOPP 0 (Adam took every recommendation):
 *   1   The key is the Art Style Guide's four words without bounds, static
 *       in the page (1A); the table already gives the figures.
 *   2   Its swatches stand in the zones' colour rules, so a colour lives in
 *       one place, and the key shows and hides with the zones: hidden with
 *       no locations, and not shown where masks do not work.
 *   3   The alt names the wounded locations alone, in the snapshot's order,
 *       each with its level in the key's words lower-cased, a semicolon
 *       between: "Tester, badly hurt: chest minor wound; left arm major
 *       wound". An unhurt body is its name and health. A Minor Wound has a
 *       word here (WOUND_WORDS) and none in the table, whose Hit Points say
 *       it. No state yet: the alt says what the colours say, and a limb's
 *       state is CL-T6's, which gives it a word of its own.
 *
 * Locked at CL-T6's STOPP 0 (Adam took every recommendation):
 *   1   The mark is a word (OQ-CL4): the one `status` prints. A letter
 *       would need a key of its own; an icon is a brief for the art.
 *   2   The row's last cell says it all, in `status`' order and words: the
 *       level, the state, "bleeding out", "tended" -- "serious wound,
 *       useless". The state is the server's word (wounds.STATE_WORDS), so
 *       one this file does not know is shown as itself; the snapshot gives
 *       a clock and a mark as true or false, so BLEEDING and TENDED are
 *       kept here and held to world/wounds.py's by
 *       tests/test_webclient_template.py TestCharScript. A clock's minutes
 *       are not sent (CLD3 (4)). The alt gains the state after the level,
 *       a semicolon still between locations; it names an unhurt location
 *       that has one, by the state alone, since healing mends a maimed
 *       location whole and leaves it maimed until surgery (wounds.heal),
 *       as `status` prints it ("head 4/4 maimed").
 *   3   The Active states list, under the key: a chip for each state and
 *       each bleeding location -- "maimed head", "useless right arm",
 *       "bleeding chest" -- in the snapshot's order, which is
 *       body.LOCATIONS' (CLD3); a location's state before its clock. The
 *       First Aid mark has no chip: the row says it. The list is hidden
 *       when it has no chip. The chips are the one place this file makes
 *       elements, since their number varies: each an <li> by
 *       document.createElement with its words as text, the list rebuilt
 *       from the snapshot each time, as pw_inventory.js does (1A's rule
 *       against markup stands).
 *
 * Locked at CL-T7's STOPP 0 (Adam took every recommendation):
 *   2   Hero Points are a block of their own, the panel's last, where the
 *       reference's combat resources stand before Survival; CL-T9 puts
 *       Combat Actions in the same block.
 *   3   The text says "n/max", the snapshot's two numbers (Art Style Guide
 *       §6, §7); the page's squares, one for each point the cap allows,
 *       repeat it for the eye and are hidden from a screen reader. The
 *       first `full` are marked and the rest cleared, so no square outlives
 *       its point. The way to the next point is never shown.
 *   4   A snapshot without `hero_points` -- an older server -- hides the
 *       block; one with the field shows the row always, at 0 as well.
 */
(function () {
    "use strict";

    var FREE = "free";
    // wounds.LEVEL_WORDS, word for word (STOPP 0, B).
    var LEVEL_WORDS = { serious: "serious wound", major: "major wound" };
    // The key's words, lower-cased, for the alt (CL-T5b, choice 3); held to
    // the page's key by tests/test_webclient_template.py TestCharPanel.
    var WOUND_WORDS = Object.assign({ minor: "minor wound" }, LEVEL_WORDS);
    // wounds.BLEEDING and wounds.TENDED, word for word (CL-T6, choice 2).
    var BLEEDING = "bleeding out";
    var TENDED = "tended";
    // A bleeding location's chip: "bleeding chest" (CL-T6, choice 3).
    var BLEEDING_CHIP = "bleeding";
    var INTACT = "intact";
    var ROWS = 7;   // the page's slots, CLD3 (1)

    // "serious wound, useless, bleeding out, tended", as wounds.report
    // builds a line, without the clock's minutes.
    function locationRow(entry) {
        var parts = [];
        var word = LEVEL_WORDS[entry.level];
        if (word) {
            parts.push(word);
        }
        if (entry.state) {
            parts.push(String(entry.state));
        }
        if (entry.bleeding) {
            parts.push(BLEEDING);
        }
        if (entry.tended) {
            parts.push(TENDED);
        }
        return {
            name: String(entry.name),
            numbers: entry.hp + "/" + entry.max,
            word: parts.join(", "),
        };
    }

    function zone(entry) {
        return { key: String(entry.key), level: String(entry.level) };
    }

    // "chest minor wound", "left arm serious wound, useless", and for an
    // unhurt location with a state "head maimed"; a level this file has no
    // word for is said as itself.
    function wound(entry) {
        var level = String(entry.level);
        var said = [];
        if (level !== INTACT) {
            said.push(WOUND_WORDS[level] || level);
        }
        if (entry.state) {
            said.push(String(entry.state));
        }
        return String(entry.name) + " " + said.join(", ");
    }

    // The Active states' chips: each state, then each running clock, with
    // the location they are true of.
    function chips(entries) {
        var out = [];
        entries.forEach(function (entry) {
            var name = String(entry.name);
            if (entry.state) {
                out.push(String(entry.state) + " " + name);
            }
            if (entry.bleeding) {
                out.push(BLEEDING_CHIP + " " + name);
            }
        });
        return out;
    }

    // The page loads pw_gauge.js first and leaves it as a global; Node
    // requires it (W5.2, lock 2B).
    var gauge = (typeof module !== "undefined" && module.exports)
        ? require("./pw_gauge.js")
        : pw_gauge;

    // Hero Points (CL-T7, CLD4): the text and how many squares are full,
    // both from `current`; null when the snapshot has no field.
    function heroRow(points) {
        if (points === undefined || points === null) {
            return null;
        }
        var current = Number(points.current);
        return {
            numbers: current + "/" + Number(points.max),
            full: current,
        };
    }

    // Combat Actions (CL-T9, CLD5): the pool's size while a fight holds the
    // body, and a square for each; null outside a fight (the server sends
    // None) and without the field. `n` alone and never `n/n`: the number
    // left at this moment is not sent (OQ-CL1).
    function combatRow(actions) {
        if (actions === undefined || actions === null) {
            return null;
        }
        var size = Number(actions.max);
        return {
            numbers: String(size),
            squares: size,
        };
    }

    function charView(snapshot) {
        var name = String(snapshot.name);
        var health = snapshot.health;
        var enc = snapshot.encumbrance;
        var view = {
            name: name,
            health: null,
            alt: name,
            locations: null,
            zones: null,
            states: null,
            hero: heroRow(snapshot.hero_points),
            combat: combatRow(snapshot.combat_actions),
            encumbrance: "Carrying " + enc.carried + "/" + enc.limit + " ENC"
                + (enc.band !== FREE ? " (overloaded)" : ""),
        };
        if (health) {
            view.health = {
                numbers: health.current + "/" + health.max,
                desc: String(health.desc),
                bar: gauge.barWidth(Number(health.current), Number(health.max)),
            };
            view.alt = name + ", " + health.desc;
        }
        var entries = snapshot.locations;
        if (entries && entries.length > 0) {
            view.locations = entries.map(locationRow);
            view.zones = entries.map(zone);
            view.states = chips(entries);
            var wounds = entries.filter(function (entry) {
                return String(entry.level) !== INTACT || Boolean(entry.state);
            });
            if (wounds.length > 0) {
                view.alt += ": " + wounds.map(wound).join("; ");
            }
        }
        return view;
    }

    function writeChar(byId, view) {
        byId("pw-char-name").textContent = view.name;
        byId("pw-char-figure").setAttribute("alt", view.alt);
        byId("pw-char-health").hidden = view.health === null;
        if (view.health !== null) {
            byId("pw-char-health-numbers").textContent = view.health.numbers;
            byId("pw-char-health-desc").textContent = view.health.desc;
            byId("pw-char-health-bar").style.width = view.health.bar;
        }
        byId("pw-char-enc").textContent = view.encumbrance;
        writeLocations(byId, view.locations);
        writeZones(byId, view.zones);
        writeStates(byId, view.states);
        // The block answers both rows (CL-T9, STOPP 0 choice 3): shown while
        // either has its field, and each row hides on its own.
        byId("pw-char-combat").hidden = view.combat === null && view.hero === null;
        writeCombat(byId, view.combat);
        writeHero(byId, view.hero);
    }

    // The squares are written by count (CL-T9, STOPP 0 choice 1): the rule
    // has no ceiling, so the page holds none. Rebuilt from the snapshot each
    // time, so no square outlives its fight.
    function writeCombat(byId, combat) {
        var box = byId("pw-char-ca-squares");
        var squares = [];
        byId("pw-char-ca").hidden = combat === null;
        if (combat !== null) {
            byId("pw-char-ca-numbers").textContent = combat.numbers;
            for (var i = 0; i < combat.squares; i++) {
                var square = document.createElement("span");
                square.className = "pw-square pw-ca-square";
                squares.push(square);
            }
        }
        box.replaceChildren.apply(box, squares);
    }

    function writeHero(byId, hero) {
        byId("pw-char-hero").hidden = hero === null;
        if (hero === null) {
            return;
        }
        byId("pw-char-hero-numbers").textContent = hero.numbers;
        var squares = byId("pw-char-hero-squares").children;
        for (var i = 0; i < squares.length; i++) {
            if (i < hero.full) {
                squares[i].setAttribute("data-full", "");
            } else {
                squares[i].removeAttribute("data-full");
            }
        }
    }

    // Rebuilt from the snapshot each time, so no chip outlives its state.
    function writeStates(byId, states) {
        var items = states || [];
        var list = byId("pw-char-states-list");
        byId("pw-char-states").hidden = items.length === 0;
        list.replaceChildren.apply(list, items.map(function (text) {
            var li = document.createElement("li");
            li.textContent = text;
            return li;
        }));
    }

    function writeZones(byId, zones) {
        var box = byId("pw-char-zones");
        box.hidden = zones === null;
        byId("pw-char-key").hidden = zones === null;
        for (var i = 0; i < box.children.length; i++) {
            box.children[i].removeAttribute("data-level");
        }
        if (zones === null) {
            return;
        }
        zones.forEach(function (z) {
            var el = byId("pw-char-zone-" + z.key);
            if (el !== null) {
                el.setAttribute("data-level", z.level);
            }
        });
    }

    function writeLocations(byId, rows) {
        byId("pw-char-locations").hidden = rows === null;
        if (rows === null) {
            return;
        }
        for (var i = 0; i < ROWS; i++) {
            var id = "pw-char-loc-" + i;
            var row = rows[i];
            byId(id).hidden = row === undefined;
            if (row !== undefined) {
                byId(id + "-name").textContent = row.name;
                byId(id + "-numbers").textContent = row.numbers;
                byId(id + "-word").textContent = row.word;
            }
        }
    }

    function start() {
        if (!document.getElementById("pw-char")) {
            return;   // a page without the panel
        }
        var byId = function (id) {
            return document.getElementById(id);
        };
        pw_state.on("char", function (snapshot) {
            writeChar(byId, charView(snapshot));
        });
    }

    if (typeof module !== "undefined" && module.exports) {
        module.exports = { charView: charView };
    }
    if (typeof pw_state !== "undefined" && typeof document !== "undefined") {
        if (document.readyState === "loading") {
            document.addEventListener("DOMContentLoaded", start);
        } else {
            start();
        }
    }
})();

/*
 * PolishedWorld webclient: the character panel (webclient decomposition
 * W5.1).
 *
 * Shows the `char` snapshot (world/client_state.py char_snapshot): the
 * name, health as numbers and its own description, the encumbrance line,
 * the untinted silhouette (WC12), and the table of the seven hit locations
 * (Character Panel CL-T4). The zones' colour and the rest of Legend's
 * combat state are the slice's later tasks (CL-T5 on).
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
 */
(function () {
    "use strict";

    var FREE = "free";
    // wounds.LEVEL_WORDS, word for word (STOPP 0, B).
    var LEVEL_WORDS = { serious: "serious wound", major: "major wound" };
    var ROWS = 7;   // the page's slots, CLD3 (1)

    function locationRow(entry) {
        return {
            name: String(entry.name),
            numbers: entry.hp + "/" + entry.max,
            word: LEVEL_WORDS[entry.level] || "",
        };
    }

    // The page loads pw_gauge.js first and leaves it as a global; Node
    // requires it (W5.2, lock 2B).
    var gauge = (typeof module !== "undefined" && module.exports)
        ? require("./pw_gauge.js")
        : pw_gauge;

    function charView(snapshot) {
        var name = String(snapshot.name);
        var health = snapshot.health;
        var enc = snapshot.encumbrance;
        var view = {
            name: name,
            health: null,
            alt: name,
            locations: null,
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

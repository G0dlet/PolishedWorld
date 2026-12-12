/*
 * Tests for web/static/polishedworld/js/pw_char.js, the character panel
 * (webclient decomposition W5.1). Run from the repo root with Node 20 or
 * later:
 *     node --test tests/js/test_pw_char.js
 * Not part of `evennia test`. Each describe() names the bug it pressures:
 *   view       the panel's words differ from what `status` prints (the
 *              numbers, health's own description), or the figure's alt
 *              does not say the character's state in words (WC14).
 *   no health  a character without a health trait (snapshot health null)
 *              throws, or shows numbers it does not have.
 *   bar        the bar shows full before health is full, runs past its
 *              track, or turns NaN/Infinity on a zero max.
 *   band       the encumbrance line differs from `inventory`'s: free gets a
 *              suffix, or ceiling is not called overloaded (inventory says
 *              overloaded for both, inventory_commands.py:63-64).
 *   writer     the renderer is not registered for "char", writes into the
 *              wrong element, writes markup instead of text, or a health
 *              row hidden once never shows again.
 *   locations  the table of hit locations (Character Panel CL-T4, CLD3)
 *              differs from what `status` prints: the rows leave the
 *              snapshot's order, a figure below 0 is floored, a Serious or
 *              Major Wound loses its word or its word drifts from
 *              wounds.LEVEL_WORDS (tests/test_webclient_template.py holds
 *              the script's table to the server's), or a snapshot without
 *              locations -- an older server, a body that cannot be read --
 *              shows a table; and the slice's keys that no panel reads yet
 *              (`hero_points`, `combat_actions`) change the rest of the view.
 */
"use strict";

const { describe, it } = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const JS = path.join(__dirname, "..", "..", "web", "static", "polishedworld", "js");
const FILE = path.join(JS, "pw_char.js");
const GAUGE_FILE = path.join(JS, "pw_gauge.js");
const { charView } = require(FILE);

// The ids the renderer writes. A literal list (W-z); the same list is in
// tests/test_webclient_template.py CHAR_IDS for the page's side.
const IDS = [
    "pw-char",
    "pw-char-name",
    "pw-char-figure",
    "pw-char-health",
    "pw-char-health-numbers",
    "pw-char-health-desc",
    "pw-char-health-bar",
    "pw-char-enc",
    "pw-char-locations",
];
// The table's seven rows (CLD3 (1): always seven), each with its three
// cells. The count is a literal (W-z), as the page's side has it.
const ROWS = 7;
const ROW_PARTS = ["", "-name", "-numbers", "-word"];
for (let i = 0; i < ROWS; i++) {
    for (const part of ROW_PARTS) {
        IDS.push("pw-char-loc-" + i + part);
    }
}

function snapshot(overrides) {
    return Object.assign(
        {
            name: "Tester",
            health: { current: 17, max: 20, desc: "wounded" },
            encumbrance: { carried: 12, limit: 20, band: "free" },
        },
        overrides || {}
    );
}

function gauge(current, max) {
    return { current: current, max: max, desc: "x" };
}

describe("view", () => {
    it("says the numbers and the description as status does", () => {
        const view = charView(snapshot());
        assert.equal(view.name, "Tester");
        assert.equal(view.health.numbers, "17/20");
        assert.equal(view.health.desc, "wounded");
    });

    it("puts the name and the state in the alt", () => {
        assert.equal(charView(snapshot()).alt, "Tester, wounded");
    });
});

describe("no health", () => {
    it("has no health row and an alt of the name alone", () => {
        const view = charView(snapshot({ health: null }));
        assert.equal(view.health, null);
        assert.equal(view.alt, "Tester");
    });
});

describe("bar", () => {
    it("is full only at full health", () => {
        assert.equal(charView(snapshot({ health: gauge(199, 200) })).health.bar, "99%");
        assert.equal(charView(snapshot({ health: gauge(20, 20) })).health.bar, "100%");
    });

    it("stays inside its track", () => {
        assert.equal(charView(snapshot({ health: gauge(25, 20) })).health.bar, "100%");
        assert.equal(charView(snapshot({ health: gauge(-3, 20) })).health.bar, "0%");
    });

    it("is empty, not NaN or Infinity, on a zero max", () => {
        assert.equal(charView(snapshot({ health: gauge(0, 0) })).health.bar, "0%");
        assert.equal(charView(snapshot({ health: gauge(5, 0) })).health.bar, "0%");
    });
});

describe("band", () => {
    const cases = [
        ["free", "Carrying 12/20 ENC"],
        ["overloaded", "Carrying 12/20 ENC (overloaded)"],
        ["ceiling", "Carrying 12/20 ENC (overloaded)"],
    ];
    for (const [band, line] of cases) {
        it(band + " reads as inventory prints it", () => {
            const enc = { carried: 12, limit: 20, band: band };
            assert.equal(charView(snapshot({ encumbrance: enc })).encumbrance, line);
        });
    }
});

// ------------------------------------------------------------------ writer

function fakeElement(id) {
    const el = {
        id: id,
        textContent: "",
        hidden: false,
        style: {},
        attrs: {},
        setAttribute(name, value) {
            this.attrs[name] = String(value);
        },
    };
    for (const sink of ["innerHTML", "outerHTML"]) {
        Object.defineProperty(el, sink, {
            set() {
                throw new Error(sink + " written on #" + id);
            },
        });
    }
    el.insertAdjacentHTML = () => {
        throw new Error("insertAdjacentHTML on #" + id);
    };
    return el;
}

// Runs the browser builds of pw_gauge.js and then pw_char.js in one
// sandbox, in the page's script order (W5.2 lock 2B), with a fake pw_state
// and document, as test_pw_state.js does for its registration. Returns the
// captured registrations and the elements.
function load(ids) {
    const elements = {};
    for (const id of ids) {
        elements[id] = fakeElement(id);
    }
    const registrations = [];
    const sandbox = vm.createContext({
        pw_state: {
            on(domain, fn) {
                registrations.push([domain, fn]);
            },
        },
        document: {
            readyState: "complete",
            getElementById(id) {
                return Object.prototype.hasOwnProperty.call(elements, id) ? elements[id] : null;
            },
            addEventListener() {
                throw new Error("readyState is complete; nothing to wait for");
            },
        },
        console: console,
    });
    for (const file of [GAUGE_FILE, FILE]) {
        vm.runInContext(fs.readFileSync(file, "utf8"), sandbox, { filename: file });
    }
    return { registrations, elements };
}

describe("writer", () => {
    it("registers one renderer, for char", () => {
        const { registrations } = load(IDS);
        assert.deepEqual(registrations.map((r) => r[0]), ["char"]);
        assert.equal(typeof registrations[0][1], "function");
    });

    it("writes each part into its element", () => {
        const { registrations, elements } = load(IDS);
        registrations[0][1](snapshot({ encumbrance: { carried: 30, limit: 20, band: "overloaded" } }), null);
        assert.equal(elements["pw-char-name"].textContent, "Tester");
        assert.equal(elements["pw-char-figure"].attrs.alt, "Tester, wounded");
        assert.equal(elements["pw-char-health"].hidden, false);
        assert.equal(elements["pw-char-health-numbers"].textContent, "17/20");
        assert.equal(elements["pw-char-health-desc"].textContent, "wounded");
        assert.equal(elements["pw-char-health-bar"].style.width, "85%");
        assert.equal(elements["pw-char-enc"].textContent, "Carrying 30/20 ENC (overloaded)");
    });

    it("writes a name with markup as text", () => {
        const { registrations, elements } = load(IDS);
        registrations[0][1](snapshot({ name: "<b>Bold</b>" }), null);
        assert.equal(elements["pw-char-name"].textContent, "<b>Bold</b>");
    });

    it("hides the health row without health and shows it again", () => {
        const { registrations, elements } = load(IDS);
        const render = registrations[0][1];
        render(snapshot({ health: null }), null);
        assert.equal(elements["pw-char-health"].hidden, true);
        assert.equal(elements["pw-char-figure"].attrs.alt, "Tester");
        render(snapshot(), null);
        assert.equal(elements["pw-char-health"].hidden, false);
    });

    it("registers nothing on a page without the panel", () => {
        const { registrations } = load([]);
        assert.deepEqual(registrations, []);
    });
});

// --------------------------------------------------------------- locations

// Seven entries as `wounds.locations_of` gives them (CLD3), one at each
// level and two below 0: the right arm at a Serious Wound, the left at a
// Major one (-max).
function locations() {
    const rows = [
        ["head", 4, 4, "intact"],
        ["chest", 3, 6, "minor"],
        ["abdomen", 0, 5, "serious"],
        ["right_arm", -1, 3, "serious"],
        ["left_arm", -3, 3, "major"],
        ["right_leg", 4, 4, "intact"],
        ["left_leg", 1, 4, "minor"],
    ];
    return rows.map(([key, hp, max, level]) => ({
        key: key, name: key.replace("_", " "), hp: hp, max: max, level: level,
        state: null, bleeding: false, tended: false,
    }));
}

describe("locations", () => {
    it("gives seven rows from seven entries, in the snapshot's order", () => {
        const view = charView(snapshot({ locations: locations() }));
        assert.deepEqual(view.locations.map((row) => row.name), [
            "head", "chest", "abdomen", "right arm", "left arm", "right leg", "left leg",
        ]);
    });

    it("gives each row its Hit Points as status prints them", () => {
        const view = charView(snapshot({ locations: locations() }));
        assert.deepEqual(view.locations.map((row) => row.numbers), [
            "4/4", "3/6", "0/5", "-1/3", "-3/3", "4/4", "1/4",
        ]);
    });

    it("keeps a figure below 0", () => {
        const view = charView(snapshot({ locations: locations() }));
        assert.equal(view.locations[3].numbers, "-1/3");
        assert.equal(view.locations[4].numbers, "-3/3");
    });

    it("names a Serious and a Major Wound, and Minor and intact not at all", () => {
        const view = charView(snapshot({ locations: locations() }));
        assert.deepEqual(view.locations.map((row) => row.word), [
            "", "", "serious wound", "serious wound", "major wound", "", "",
        ]);
    });

    it("has no table without locations, from an older server", () => {
        assert.equal(charView(snapshot()).locations, null);
    });

    it("has no table for a body that cannot be read", () => {
        assert.equal(charView(snapshot({ health: null, locations: [] })).locations, null);
    });

    it("keeps the rest of the view as it was", () => {
        const today = charView(snapshot());
        const tomorrow = charView(snapshot({
            locations: locations(),
            hero_points: { current: 2, max: 4 },
            combat_actions: null,
        }));
        delete today.locations;
        delete tomorrow.locations;
        assert.deepEqual(tomorrow, today);
    });
});

describe("locations writer", () => {
    it("writes each row into its slot, in order", () => {
        const { registrations, elements } = load(IDS);
        registrations[0][1](snapshot({ locations: locations() }), null);
        assert.equal(elements["pw-char-locations"].hidden, false);
        const cells = [];
        for (let i = 0; i < ROWS; i++) {
            assert.equal(elements["pw-char-loc-" + i].hidden, false, "row " + i);
            cells.push(["-name", "-numbers", "-word"].map(
                (part) => elements["pw-char-loc-" + i + part].textContent));
        }
        assert.deepEqual(cells[0], ["head", "4/4", ""]);
        assert.deepEqual(cells[3], ["right arm", "-1/3", "serious wound"]);
        assert.deepEqual(cells[4], ["left arm", "-3/3", "major wound"]);
        assert.deepEqual(cells[6], ["left leg", "1/4", ""]);
    });

    it("writes a location's name as text", () => {
        const { registrations, elements } = load(IDS);
        const entries = locations();
        entries[0].name = "<b>head</b>";
        registrations[0][1](snapshot({ locations: entries }), null);
        assert.equal(elements["pw-char-loc-0-name"].textContent, "<b>head</b>");
    });

    it("hides the table without locations and shows it again", () => {
        const { registrations, elements } = load(IDS);
        const render = registrations[0][1];
        render(snapshot({ locations: locations() }), null);
        render(snapshot(), null);
        assert.equal(elements["pw-char-locations"].hidden, true);
        render(snapshot({ locations: [] }), null);
        assert.equal(elements["pw-char-locations"].hidden, true);
        render(snapshot({ locations: locations() }), null);
        assert.equal(elements["pw-char-locations"].hidden, false);
    });

    it("hides a row the snapshot has no entry for", () => {
        const { registrations, elements } = load(IDS);
        const render = registrations[0][1];
        render(snapshot({ locations: locations() }), null);
        render(snapshot({ locations: locations().slice(0, 6) }), null);
        assert.equal(elements["pw-char-loc-5"].hidden, false);
        assert.equal(elements["pw-char-loc-6"].hidden, true);
    });
});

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
 *   zones      the figure's seven zones (Character Panel CL-T5a, STOPP 0
 *              choices 3 and 4) lose the level their entry gives, a zone
 *              keeps a wound's colour when the next snapshot has it intact,
 *              or a snapshot without locations leaves the zones tinted. A
 *              zone is found by its entry's key, so a reordered list still
 *              colours the right limb; which mask a key gets is the
 *              stylesheet's, held by tests/test_webclient_theme.py.
 *   alt        the figure's alt (Character Panel CL-T5b, STOPP 0 choice 3)
 *              no longer says in words what the zones' colours say: a
 *              wounded location goes unnamed, loses its level's word or its
 *              place in the snapshot's order, an unhurt one is named, or a
 *              Minor Wound -- which the table leaves to its Hit Points -- has
 *              no word. The words are the key's, lower-cased
 *              (tests/test_webclient_template.py holds the two together).
 *   key        the key under the table (CL-T5b, choice 2) shows when the
 *              zones do not, so it would explain colours no limb carries.
 *   states     a location's state, its bleeding and its First Aid mark
 *              (Character Panel CL-T6, CLD3) are not said in words of their
 *              own on its row: a useless arm reads as its level alone, a
 *              maimed limb reads as useless, the words leave `status`' order
 *              or `status`' own words (tests/test_webclient_template.py
 *              holds bleeding out and tended to the server's), a state the
 *              client does not know is dropped, or the figure's alt leaves
 *              the state out, or leaves out an unhurt location that has one.
 *   chips      the Active states list (CL-T6, STOPP 0 choice 3) gives
 *              tended a chip, a bleeding chip without its location, a chip
 *              out of the snapshot's order, shows the list empty, or keeps
 *              the last snapshot's chips.
 *   hero       Hero Points (Character Panel CL-T7, CLD4) lose `status`'
 *              "n/max", the max is typed rather than read, the squares are
 *              counted from the max, a square outlives its point, the row is
 *              hidden at 0, or a snapshot without the field -- an older
 *              server -- shows a row or throws.
 *   combat     Combat Actions (Character Panel CL-T9, CLD5) show outside a
 *              fight, say a number left that the server never sent (n/n
 *              where CLD5 gives n), write a square too few or too many, keep
 *              the last fight's squares or row, or the block that holds
 *              both rows (STOPP 0 choice 3) is hidden while one of them has
 *              its field, or shown while neither has.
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
    "pw-char-zones",
    "pw-char-key",
    "pw-char-states",
    "pw-char-states-list",
    "pw-char-combat",
    "pw-char-ca",
    "pw-char-ca-numbers",
    "pw-char-ca-squares",
    "pw-char-hero",
    "pw-char-hero-numbers",
    "pw-char-hero-squares",
];
// The Hero Points squares, the page's (CLD4 (2)); a literal (W-z), held to
// world/hero_points.CAP on the page's side by tests/test_webclient_template.py.
const SQUARES = 4;
// The figure's seven zones, one per location key, in body.LOCATIONS' order.
// A literal (W-z); tests/test_webclient_template.py ZONES holds the same and
// holds it to the server's.
const ZONES = ["head", "chest", "abdomen", "right_arm", "left_arm", "right_leg", "left_leg"];
for (const key of ZONES) {
    IDS.push("pw-char-zone-" + key);
}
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
        children: [],
        setAttribute(name, value) {
            this.attrs[name] = String(value);
        },
        removeAttribute(name) {
            delete this.attrs[name];
        },
        replaceChildren(...kids) {
            this.children = kids;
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
            createElement(tag) {
                const el = fakeElement(null);
                el.tagName = tag;
                return el;
            },
        },
        console: console,
    });
    // The zones' box holds the zones, as the page's markup does.
    if (elements["pw-char-zones"]) {
        elements["pw-char-zones"].children = ZONES
            .filter((key) => elements["pw-char-zone-" + key])
            .map((key) => elements["pw-char-zone-" + key]);
    }
    // The combat block and its two rows start hidden, as the page's markup
    // has them (tests/test_webclient_template.py), so a row that is never
    // hidden again after a fight (CLM48) is told from one never hidden.
    for (const id of ["pw-char-combat", "pw-char-ca", "pw-char-hero"]) {
        if (elements[id]) {
            elements[id].hidden = true;
        }
    }
    // The squares' box holds its squares, as the page's markup does.
    if (elements["pw-char-hero-squares"]) {
        elements["pw-char-hero-squares"].children =
            Array.from({ length: SQUARES }, () => fakeElement(null));
    }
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
        // The alt names the wounds now (CL-T5b); describe("alt") tests it.
        for (const view of [today, tomorrow]) {
            delete view.locations;
            delete view.zones;
            delete view.alt;
            delete view.states;
            delete view.hero;   // describe("hero") tests it (CL-T7)
        }
        // combat_actions: null is no row (describe("combat"), CL-T9).
        assert.equal(tomorrow.combat, null);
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

// ------------------------------------------------------------------- zones

function levels(elements) {
    return ZONES.map((key) => elements["pw-char-zone-" + key].attrs["data-level"]);
}

describe("zones", () => {
    it("gives each zone its entry's key and level, intact too", () => {
        const view = charView(snapshot({ locations: locations() }));
        assert.deepEqual(view.zones, [
            { key: "head", level: "intact" },
            { key: "chest", level: "minor" },
            { key: "abdomen", level: "serious" },
            { key: "right_arm", level: "serious" },
            { key: "left_arm", level: "major" },
            { key: "right_leg", level: "intact" },
            { key: "left_leg", level: "minor" },
        ]);
    });

    it("has no zones without locations, or for a body that cannot be read", () => {
        assert.equal(charView(snapshot()).zones, null);
        assert.equal(charView(snapshot({ locations: [] })).zones, null);
    });
});

describe("zones writer", () => {
    it("writes each zone's level on the zone its key names", () => {
        const { registrations, elements } = load(IDS);
        registrations[0][1](snapshot({ locations: locations() }), null);
        assert.equal(elements["pw-char-zones"].hidden, false);
        assert.deepEqual(levels(elements), [
            "intact", "minor", "serious", "serious", "major", "intact", "minor",
        ]);
    });

    it("finds a zone by its key, not by its place in the list", () => {
        const { registrations, elements } = load(IDS);
        registrations[0][1](snapshot({ locations: locations().reverse() }), null);
        assert.equal(elements["pw-char-zone-left_arm"].attrs["data-level"], "major");
        assert.equal(elements["pw-char-zone-head"].attrs["data-level"], "intact");
    });

    it("turns a wounded zone intact when the next snapshot has it intact", () => {
        const { registrations, elements } = load(IDS);
        const render = registrations[0][1];
        render(snapshot({ locations: locations() }), null);
        const healed = locations().map((entry) => Object.assign(entry, { level: "intact" }));
        render(snapshot({ locations: healed }), null);
        assert.deepEqual(levels(elements), ZONES.map(() => "intact"));
    });

    it("hides the zones without locations, untinted, and shows them again", () => {
        const { registrations, elements } = load(IDS);
        const render = registrations[0][1];
        render(snapshot({ locations: locations() }), null);
        render(snapshot(), null);
        assert.equal(elements["pw-char-zones"].hidden, true);
        assert.deepEqual(levels(elements), ZONES.map(() => undefined));
        render(snapshot({ locations: locations() }), null);
        assert.equal(elements["pw-char-zones"].hidden, false);
    });

    it("leaves a zone untinted that the snapshot has no entry for", () => {
        const { registrations, elements } = load(IDS);
        const render = registrations[0][1];
        render(snapshot({ locations: locations() }), null);
        render(snapshot({ locations: locations().slice(0, 6) }), null);
        assert.equal(elements["pw-char-zone-right_leg"].attrs["data-level"], "intact");
        assert.equal(elements["pw-char-zone-left_leg"].attrs["data-level"], undefined);
    });

    it("skips a key the page has no zone for", () => {
        const { registrations, elements } = load(IDS);
        const entries = locations();
        entries.push(Object.assign({}, entries[0], { key: "tail", level: "major" }));
        registrations[0][1](snapshot({ locations: entries }), null);
        assert.equal(elements["pw-char-zone-head"].attrs["data-level"], "intact");
    });
});

// --------------------------------------------------------------------- alt

// A body as `wounds.locations_of` gives it, every location intact but those
// named: [[key, level], ...].
function body(wounded) {
    const levels = Object.fromEntries(wounded);
    return ZONES.map((key) => ({
        key: key, name: key.replace("_", " "), hp: 1, max: 4,
        level: levels[key] || "intact", state: null, bleeding: false, tended: false,
    }));
}

function health(desc) {
    return { current: 10, max: 20, desc: desc };
}

describe("alt", () => {
    it("names no location for an unhurt body", () => {
        const view = charView(snapshot({ health: health("healthy"), locations: body([]) }));
        assert.equal(view.alt, "Tester, healthy");
    });

    it("names one wound with its level, a Minor Wound too", () => {
        const view = charView(snapshot({
            health: health("bruised"), locations: body([["chest", "minor"]]),
        }));
        assert.equal(view.alt, "Tester, bruised: chest minor wound");
    });

    it("names two wounds in the snapshot's order, a semicolon between", () => {
        const view = charView(snapshot({
            health: health("badly hurt"),
            locations: body([["left_arm", "major"], ["head", "serious"]]),
        }));
        assert.equal(view.alt, "Tester, badly hurt: head serious wound; left arm major wound");
    });

    it("names every wounded location and no intact one", () => {
        const view = charView(snapshot({ locations: locations() }));
        assert.equal(view.alt, "Tester, wounded: chest minor wound; abdomen serious wound; "
            + "right arm serious wound; left arm major wound; left leg minor wound");
    });

    it("names the wounds without health, after the name", () => {
        const view = charView(snapshot({ health: null, locations: body([["chest", "minor"]]) }));
        assert.equal(view.alt, "Tester: chest minor wound");
    });

    it("says a level the client has no word for as itself", () => {
        const view = charView(snapshot({ locations: body([["head", "grave"]]) }));
        assert.equal(view.alt, "Tester, wounded: head grave");
    });

    it("says a location's state after its level", () => {
        const entries = body([["left_arm", "serious"]]);
        entries[4].state = "useless";
        const view = charView(snapshot({ health: health("badly hurt"), locations: entries }));
        assert.equal(view.alt, "Tester, badly hurt: left arm serious wound, useless");
    });

    it("keeps the semicolon between locations that have states", () => {
        const entries = body([["chest", "major"], ["left_arm", "serious"]]);
        entries[1].state = "maimed";
        entries[4].state = "useless";
        const view = charView(snapshot({ health: health("badly hurt"), locations: entries }));
        assert.equal(view.alt, "Tester, badly hurt: chest major wound, maimed; "
            + "left arm serious wound, useless");
    });

    it("names an unhurt location that has a state, by its state alone", () => {
        // Healing mends a maimed location to whole and leaves it maimed
        // until surgery (wounds.heal), as `status` prints it: head 4/4 maimed.
        const entries = body([]);
        entries[0].state = "maimed";
        const view = charView(snapshot({ health: health("healthy"), locations: entries }));
        assert.equal(view.alt, "Tester, healthy: head maimed");
    });

    it("says neither bleeding nor the First Aid mark", () => {
        // The alt says what the colours say, and the state (Rev 7's note);
        // the row and the chips say the rest.
        const entries = body([["chest", "major"]]);
        Object.assign(entries[1], { state: "maimed", bleeding: true, tended: true });
        const view = charView(snapshot({ locations: entries }));
        assert.equal(view.alt, "Tester, wounded: chest major wound, maimed");
    });

    it("writes the alt with the wounds on the figure", () => {
        const { registrations, elements } = load(IDS);
        registrations[0][1](snapshot({ locations: body([["right_leg", "serious"]]) }), null);
        assert.equal(elements["pw-char-figure"].attrs.alt, "Tester, wounded: right leg serious wound");
    });
});

// --------------------------------------------------------------------- key

describe("key writer", () => {
    it("shows the key with the zones, hides it without them, and shows it again", () => {
        const { registrations, elements } = load(IDS);
        const render = registrations[0][1];
        render(snapshot({ locations: locations() }), null);
        assert.equal(elements["pw-char-key"].hidden, false);
        render(snapshot(), null);
        assert.equal(elements["pw-char-key"].hidden, true);
        render(snapshot({ locations: [] }), null);
        assert.equal(elements["pw-char-key"].hidden, true);
        render(snapshot({ locations: locations() }), null);
        assert.equal(elements["pw-char-key"].hidden, false);
    });
});

// ------------------------------------------------------------------ states

// locations() with what is true of some of them: [[key, fields], ...].
function marked(marks) {
    const fields = Object.fromEntries(marks);
    return locations().map((entry) => Object.assign(entry, fields[entry.key] || {}));
}

function word(view, key) {
    return view.locations[ZONES.indexOf(key)].word;
}

describe("states", () => {
    it("says a useless arm's state after its level", () => {
        const view = charView(snapshot({ locations: marked([["right_arm", { state: "useless" }]]) }));
        assert.equal(word(view, "right_arm"), "serious wound, useless");
    });

    it("says maimed as maimed", () => {
        const view = charView(snapshot({ locations: marked([["left_arm", { state: "maimed" }]]) }));
        assert.equal(word(view, "left_arm"), "major wound, maimed");
    });

    it("says a bleeding location as status does, without its minutes", () => {
        const view = charView(snapshot({ locations: marked([["left_arm", { bleeding: true }]]) }));
        assert.equal(word(view, "left_arm"), "major wound, bleeding out");
    });

    it("says tended, after no word for a Minor Wound", () => {
        const view = charView(snapshot({ locations: marked([["chest", { tended: true }]]) }));
        assert.equal(word(view, "chest"), "tended");
    });

    it("says all four in status' order", () => {
        const view = charView(snapshot({ locations: marked([
            ["left_arm", { state: "maimed", bleeding: true, tended: true }],
        ]) }));
        assert.equal(word(view, "left_arm"), "major wound, maimed, bleeding out, tended");
    });

    it("says a state the client does not know as its own word", () => {
        const view = charView(snapshot({ locations: marked([["left_arm", { state: "severed" }]]) }));
        assert.equal(word(view, "left_arm"), "major wound, severed");
    });

    it("says an unhurt location's state alone", () => {
        const view = charView(snapshot({ locations: marked([["head", { state: "maimed" }]]) }));
        assert.equal(word(view, "head"), "maimed");
    });

    it("leaves a row with nothing true of it as before", () => {
        const view = charView(snapshot({ locations: marked([["right_arm", { state: "useless" }]]) }));
        assert.deepEqual(view.locations.map((row) => row.word), [
            "", "", "serious wound", "serious wound, useless", "major wound", "", "",
        ]);
    });
});

describe("chips", () => {
    it("gives a chip for each state and each bleeding location, in the snapshot's order", () => {
        const view = charView(snapshot({ locations: marked([
            ["head", { state: "maimed" }],
            ["chest", { bleeding: true }],
            ["right_arm", { state: "useless" }],
            ["left_arm", { state: "maimed", bleeding: true }],
        ]) }));
        assert.deepEqual(view.states, [
            "maimed head", "bleeding chest", "useless right arm", "maimed left arm", "bleeding left arm",
        ]);
    });

    it("gives tended no chip", () => {
        const view = charView(snapshot({ locations: marked([["chest", { tended: true }]]) }));
        assert.deepEqual(view.states, []);
    });

    it("names the bleeding location", () => {
        const view = charView(snapshot({ locations: marked([["abdomen", { bleeding: true }]]) }));
        assert.deepEqual(view.states, ["bleeding abdomen"]);
    });

    it("has none for a body with no state", () => {
        assert.deepEqual(charView(snapshot({ locations: locations() })).states, []);
    });

    it("has no list without locations, or for a body that cannot be read", () => {
        assert.equal(charView(snapshot()).states, null);
        assert.equal(charView(snapshot({ locations: [] })).states, null);
    });
});

function chips(elements) {
    return elements["pw-char-states-list"].children.map((li) => [li.tagName, li.textContent]);
}

describe("chips writer", () => {
    it("writes each chip as an item, and shows the list", () => {
        const { registrations, elements } = load(IDS);
        registrations[0][1](snapshot({ locations: marked([
            ["chest", { bleeding: true }], ["right_arm", { state: "useless" }],
        ]) }), null);
        assert.equal(elements["pw-char-states"].hidden, false);
        assert.deepEqual(chips(elements), [["li", "bleeding chest"], ["li", "useless right arm"]]);
    });

    it("hides the list when no state is left", () => {
        const { registrations, elements } = load(IDS);
        const render = registrations[0][1];
        render(snapshot({ locations: marked([["right_arm", { state: "useless" }]]) }), null);
        render(snapshot({ locations: locations() }), null);
        assert.equal(elements["pw-char-states"].hidden, true);
        assert.deepEqual(chips(elements), []);
    });

    it("keeps no chip from the last snapshot", () => {
        const { registrations, elements } = load(IDS);
        const render = registrations[0][1];
        render(snapshot({ locations: marked([
            ["chest", { bleeding: true }], ["right_arm", { state: "useless" }],
        ]) }), null);
        render(snapshot({ locations: marked([["left_leg", { state: "maimed" }]]) }), null);
        assert.deepEqual(chips(elements), [["li", "maimed left leg"]]);
    });

    it("hides the list without locations, and shows it again", () => {
        const { registrations, elements } = load(IDS);
        const render = registrations[0][1];
        render(snapshot({ locations: marked([["right_arm", { state: "useless" }]]) }), null);
        render(snapshot(), null);
        assert.equal(elements["pw-char-states"].hidden, true);
        assert.deepEqual(chips(elements), []);
        render(snapshot({ locations: marked([["right_arm", { state: "useless" }]]) }), null);
        assert.equal(elements["pw-char-states"].hidden, false);
    });

    it("writes a chip's location as text", () => {
        const { registrations, elements } = load(IDS);
        const entries = marked([["head", { state: "maimed" }]]);
        entries[0].name = "<b>head</b>";
        registrations[0][1](snapshot({ locations: entries }), null);
        assert.deepEqual(chips(elements), [["li", "maimed <b>head</b>"]]);
    });
});

// --------------------------------------------------------------- hero

function full(elements) {
    return elements["pw-char-hero-squares"].children.map((sq) => "data-full" in sq.attrs);
}

describe("hero", () => {
    it("says n/max as hero and sheet do", () => {
        const view = charView(snapshot({ hero_points: { current: 2, max: 4 } }));
        assert.deepEqual(view.hero, { numbers: "2/4", full: 2 });
    });

    it("keeps the row at 0", () => {
        const view = charView(snapshot({ hero_points: { current: 0, max: 4 } }));
        assert.deepEqual(view.hero, { numbers: "0/4", full: 0 });
    });

    it("reads the max from the snapshot", () => {
        const view = charView(snapshot({ hero_points: { current: 4, max: 7 } }));
        assert.equal(view.hero.numbers, "4/7");
        assert.equal(view.hero.full, 4);
    });

    it("has no row without the field, from an older server", () => {
        assert.equal(charView(snapshot()).hero, null);
        assert.equal(charView(snapshot({ hero_points: null })).hero, null);
    });
});

describe("hero writer", () => {
    it("writes the numbers and fills a square for each point held", () => {
        const { registrations, elements } = load(IDS);
        registrations[0][1](snapshot({ hero_points: { current: 2, max: 4 } }), null);
        assert.equal(elements["pw-char-combat"].hidden, false);
        assert.equal(elements["pw-char-hero-numbers"].textContent, "2/4");
        assert.deepEqual(full(elements), [true, true, false, false]);
    });

    it("shows the row at 0 with every square empty", () => {
        const { registrations, elements } = load(IDS);
        registrations[0][1](snapshot({ hero_points: { current: 0, max: 4 } }), null);
        assert.equal(elements["pw-char-combat"].hidden, false);
        assert.equal(elements["pw-char-hero-numbers"].textContent, "0/4");
        assert.deepEqual(full(elements), [false, false, false, false]);
    });

    it("empties a square when its point is spent", () => {
        const { registrations, elements } = load(IDS);
        const render = registrations[0][1];
        render(snapshot({ hero_points: { current: 3, max: 4 } }), null);
        render(snapshot({ hero_points: { current: 1, max: 4 } }), null);
        assert.deepEqual(full(elements), [true, false, false, false]);
        render(snapshot({ hero_points: { current: 4, max: 4 } }), null);
        assert.deepEqual(full(elements), [true, true, true, true]);
    });

    it("hides the block without the field, and shows it again", () => {
        const { registrations, elements } = load(IDS);
        const render = registrations[0][1];
        render(snapshot(), null);
        assert.equal(elements["pw-char-combat"].hidden, true);
        assert.equal(elements["pw-char-hero"].hidden, true);
        render(snapshot({ hero_points: { current: 2, max: 4 } }), null);
        assert.equal(elements["pw-char-combat"].hidden, false);
        assert.equal(elements["pw-char-hero"].hidden, false);
    });

    it("hides its own row, not the block, in a fight without the field", () => {
        // CL-T9, STOPP 0 choice 3: the block answers both rows.
        const { registrations, elements } = load(IDS);
        registrations[0][1](snapshot({ combat_actions: { max: 2 } }), null);
        assert.equal(elements["pw-char-combat"].hidden, false);
        assert.equal(elements["pw-char-hero"].hidden, true);
        assert.equal(elements["pw-char-ca"].hidden, false);
    });
});

// --------------------------------------------------------------- combat

function caSquares(elements) {
    return elements["pw-char-ca-squares"].children;
}

describe("combat", () => {
    it("says the pool's size alone, never a number left", () => {
        // CLD5: the reference's 3/3 is 3; OQ-CL1 is open.
        const view = charView(snapshot({ combat_actions: { max: 3 } }));
        assert.deepEqual(view.combat, { numbers: "3", squares: 3 });
    });

    it("reads four, a shield's one more", () => {
        const view = charView(snapshot({ combat_actions: { max: 4 } }));
        assert.deepEqual(view.combat, { numbers: "4", squares: 4 });
    });

    it("keeps the row at 0, a body that does not defend", () => {
        const view = charView(snapshot({ combat_actions: { max: 0 } }));
        assert.deepEqual(view.combat, { numbers: "0", squares: 0 });
    });

    it("has no row outside a fight", () => {
        assert.equal(charView(snapshot({ combat_actions: null })).combat, null);
    });

    it("has no row without the field, from an older server", () => {
        assert.equal(charView(snapshot()).combat, null);
    });
});

describe("combat writer", () => {
    it("shows the row in a fight, with a square for each action", () => {
        const { registrations, elements } = load(IDS);
        registrations[0][1](snapshot({
            combat_actions: { max: 3 }, hero_points: { current: 2, max: 4 },
        }), null);
        assert.equal(elements["pw-char-combat"].hidden, false);
        assert.equal(elements["pw-char-ca"].hidden, false);
        assert.equal(elements["pw-char-ca-numbers"].textContent, "3");
        const squares = caSquares(elements);
        assert.equal(squares.length, 3);
        for (const sq of squares) {
            assert.equal(sq.tagName, "span");
            assert.equal(sq.className, "pw-square pw-ca-square");
        }
    });

    it("writes the squares anew, as the pool grows and shrinks", () => {
        const { registrations, elements } = load(IDS);
        const render = registrations[0][1];
        render(snapshot({ combat_actions: { max: 4 } }), null);
        assert.equal(caSquares(elements).length, 4);
        render(snapshot({ combat_actions: { max: 2 } }), null);
        assert.equal(caSquares(elements).length, 2);
        assert.equal(elements["pw-char-ca-numbers"].textContent, "2");
        render(snapshot({ combat_actions: { max: 5 } }), null);
        assert.equal(caSquares(elements).length, 5);
    });

    it("shows the row at 0 with no square", () => {
        const { registrations, elements } = load(IDS);
        registrations[0][1](snapshot({ combat_actions: { max: 0 } }), null);
        assert.equal(elements["pw-char-ca"].hidden, false);
        assert.equal(elements["pw-char-ca-numbers"].textContent, "0");
        assert.equal(caSquares(elements).length, 0);
    });

    it("hides the row outside a fight and keeps the Hero Points", () => {
        const { registrations, elements } = load(IDS);
        registrations[0][1](snapshot({
            combat_actions: null, hero_points: { current: 2, max: 4 },
        }), null);
        assert.equal(elements["pw-char-ca"].hidden, true);
        assert.equal(elements["pw-char-combat"].hidden, false);
        assert.equal(elements["pw-char-hero"].hidden, false);
    });

    it("hides the row and empties it when the fight ends", () => {
        const { registrations, elements } = load(IDS);
        const render = registrations[0][1];
        render(snapshot({ combat_actions: { max: 2 }, hero_points: { current: 1, max: 4 } }), null);
        render(snapshot({ combat_actions: null, hero_points: { current: 1, max: 4 } }), null);
        assert.equal(elements["pw-char-ca"].hidden, true);
        assert.equal(caSquares(elements).length, 0);
    });

    it("hides the block when neither row has its field", () => {
        const { registrations, elements } = load(IDS);
        const render = registrations[0][1];
        render(snapshot({ combat_actions: { max: 2 } }), null);
        assert.equal(elements["pw-char-combat"].hidden, false);
        render(snapshot(), null);
        assert.equal(elements["pw-char-combat"].hidden, true);
        assert.equal(elements["pw-char-ca"].hidden, true);
        assert.equal(elements["pw-char-hero"].hidden, true);
    });
});

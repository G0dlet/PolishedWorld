/*
 * Tests for web/static/polishedworld/js/pw_survival.js, the survival panel
 * (webclient decomposition W5.2). Run from the repo root with Node 20 or
 * later:
 *     node --test tests/js/test_pw_survival.js
 * Not part of `evennia test`. Each describe() names the bug it pressures:
 *   view        a gauge's words differ from what `status` prints (the
 *               numbers, the gauge's own description), or one gauge's
 *               values land under another's name.
 *   missing     a character without one of the traits (snapshot value null,
 *               or the key absent) throws, or shows numbers it does not have.
 *   direction   the fatigue bar is drawn inverted: the server's gauge counts
 *               energy (100 fresh, 0 debilitated), as hunger and thirst do.
 *   warmth      the word `status` says is lost, a comfortable body is given
 *               a side, the row shows a word a snapshot without one does not
 *               have, or a missing row takes the gauges with it (Cold and
 *               Heat TH-T6).
 *   wet         a dry body has a row, or a wet one has none; the word status
 *               says is lost; or a server or a page that is older than the row
 *               takes the rest of the panel with it (Wet WT-T6).
 *   writer      the renderer is not registered for "survival", writes into
 *               the wrong element, writes markup instead of text, or a row
 *               hidden once never shows again.
 */
"use strict";

const { describe, it } = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const JS = path.join(__dirname, "..", "..", "web", "static", "polishedworld", "js");
const FILE = path.join(JS, "pw_survival.js");
const GAUGE_FILE = path.join(JS, "pw_gauge.js");
const { survivalView } = require(FILE);

// The ids the renderer writes. A literal list (W-z); the same list is in
// tests/test_webclient_template.py SURVIVAL_IDS for the page's side.
const IDS = [
    "pw-survival",
    "pw-survival-hunger",
    "pw-survival-hunger-numbers",
    "pw-survival-hunger-desc",
    "pw-survival-hunger-bar",
    "pw-survival-thirst",
    "pw-survival-thirst-numbers",
    "pw-survival-thirst-desc",
    "pw-survival-thirst-bar",
    "pw-survival-fatigue",
    "pw-survival-fatigue-numbers",
    "pw-survival-fatigue-desc",
    "pw-survival-fatigue-bar",
    "pw-survival-warmth",
    "pw-survival-warmth-word",
    "pw-survival-wet",
    "pw-survival-wet-word",
];

function snapshot(overrides) {
    return Object.assign(
        {
            hunger: { current: 45, max: 100, desc: "hungry" },
            thirst: { current: 12, max: 100, desc: "dying of thirst" },
            fatigue: { current: 81, max: 100, desc: "fresh" },
            warmth: { word: "chilly", side: "cold" },
            wet: "damp",
        },
        overrides || {}
    );
}

describe("view", () => {
    it("says each gauge's numbers and description as status does", () => {
        const view = survivalView(snapshot());
        assert.deepEqual(
            ["hunger", "thirst", "fatigue"].map((k) => [view[k].numbers, view[k].desc]),
            [["45/100", "hungry"], ["12/100", "dying of thirst"], ["81/100", "fresh"]]
        );
    });

    it("draws each bar from its own gauge", () => {
        const view = survivalView(snapshot());
        assert.deepEqual(
            [view.hunger.bar, view.thirst.bar, view.fatigue.bar],
            ["45%", "12%", "81%"]
        );
    });
});

describe("missing", () => {
    it("has no row for a null gauge and keeps the others", () => {
        const view = survivalView(snapshot({ thirst: null }));
        assert.equal(view.thirst, null);
        assert.equal(view.hunger.numbers, "45/100");
        assert.equal(view.fatigue.numbers, "81/100");
    });

    it("has no row for a gauge the snapshot lacks", () => {
        const snap = snapshot();
        delete snap.fatigue;
        assert.equal(survivalView(snap).fatigue, null);
    });
});

describe("direction", () => {
    it("draws fatigue full when fresh and empty when debilitated", () => {
        const full = survivalView(snapshot({ fatigue: { current: 100, max: 100, desc: "fresh" } }));
        const empty = survivalView(snapshot({ fatigue: { current: 0, max: 100, desc: "debilitated" } }));
        assert.equal(full.fatigue.bar, "100%");
        assert.equal(empty.fatigue.bar, "0%");
    });
});

describe("warmth", () => {
    it("says the word and its side", () => {
        assert.deepEqual(survivalView(snapshot()).warmth, { word: "chilly", side: "cold" });
        assert.deepEqual(
            survivalView(snapshot({ warmth: { word: "warm", side: "heat" } })).warmth,
            { word: "warm", side: "heat" }
        );
    });

    it("has no side in comfort", () => {
        const view = survivalView(snapshot({ warmth: { word: "comfortable", side: null } }));
        assert.deepEqual(view.warmth, { word: "comfortable", side: null });
    });

    it("has no row from a server that does not send it", () => {
        const snap = snapshot();
        delete snap.warmth;
        const view = survivalView(snap);
        assert.equal(view.warmth, null);
        assert.equal(view.hunger.numbers, "45/100");
    });
});

describe("wet", () => {
    it("says each word", () => {
        assert.deepEqual(
            ["damp", "wet", "soaked"].map((word) => survivalView(snapshot({ wet: word })).wet),
            ["damp", "wet", "soaked"]
        );
    });

    it("has no row for a dry body", () => {
        assert.equal(survivalView(snapshot({ wet: null })).wet, null);
    });

    it("has no row from a server that does not send the wet", () => {
        const snap = snapshot();
        delete snap.wet;
        const view = survivalView(snap);
        assert.equal(view.wet, null);
        assert.deepEqual(view.warmth, { word: "chilly", side: "cold" });
    });
});

// ------------------------------------------------------------------ writer

function fakeElement(id) {
    const el = {
        id: id,
        textContent: "",
        hidden: false,
        style: {},
        attributes: {},
        setAttribute(name, value) {
            el.attributes[name] = String(value);
        },
        removeAttribute(name) {
            delete el.attributes[name];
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

// Runs the browser builds of pw_gauge.js and then pw_survival.js in one
// sandbox, in the page's script order, with a fake pw_state and document.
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
    it("registers one renderer, for survival", () => {
        const { registrations } = load(IDS);
        assert.deepEqual(registrations.map((r) => r[0]), ["survival"]);
        assert.equal(typeof registrations[0][1], "function");
    });

    it("writes each gauge into its own elements", () => {
        const { registrations, elements } = load(IDS);
        registrations[0][1](snapshot(), null);
        const got = {};
        for (const key of ["hunger", "thirst", "fatigue"]) {
            const id = "pw-survival-" + key;
            got[key] = [
                elements[id].hidden,
                elements[id + "-numbers"].textContent,
                elements[id + "-desc"].textContent,
                elements[id + "-bar"].style.width,
            ];
        }
        assert.deepEqual(got, {
            hunger: [false, "45/100", "hungry", "45%"],
            thirst: [false, "12/100", "dying of thirst", "12%"],
            fatigue: [false, "81/100", "fresh", "81%"],
        });
    });

    it("writes a description with markup as text", () => {
        const { registrations, elements } = load(IDS);
        registrations[0][1](snapshot({ hunger: { current: 1, max: 100, desc: "<b>x</b>" } }), null);
        assert.equal(elements["pw-survival-hunger-desc"].textContent, "<b>x</b>");
    });

    it("hides a row without its gauge and shows it again", () => {
        const { registrations, elements } = load(IDS);
        const render = registrations[0][1];
        render(snapshot({ thirst: null }), null);
        assert.equal(elements["pw-survival-thirst"].hidden, true);
        assert.equal(elements["pw-survival-hunger"].hidden, false);
        render(snapshot(), null);
        assert.equal(elements["pw-survival-thirst"].hidden, false);
    });

    it("writes the warmth and marks its side, and unmarks it in comfort", () => {
        const { registrations, elements } = load(IDS);
        const render = registrations[0][1];
        const row = elements["pw-survival-warmth"];
        const word = elements["pw-survival-warmth-word"];
        const seen = [];
        for (const warmth of [
            { word: "chilly", side: "cold" },
            { word: "comfortable", side: null },
            { word: "<b>hot</b>", side: "heat" },
        ]) {
            render(snapshot({ warmth: warmth }), null);
            seen.push([row.hidden, word.textContent, Object.assign({}, row.attributes)]);
        }
        assert.deepEqual(seen, [
            [false, "chilly", { "data-side": "cold" }],
            [false, "comfortable", {}],
            [false, "<b>hot</b>", { "data-side": "heat" }],
        ]);
    });

    it("hides the warmth when the snapshot has none", () => {
        const { registrations, elements } = load(IDS);
        const snap = snapshot();
        delete snap.warmth;
        registrations[0][1](snap, null);
        assert.equal(elements["pw-survival-warmth"].hidden, true);
        assert.equal(elements["pw-survival-fatigue"].hidden, false);
    });

    it("writes the gauges on an older page, without the warmth's row", () => {
        const { registrations, elements } = load(IDS.filter((id) => !id.includes("warmth")));
        registrations[0][1](snapshot(), null);
        assert.equal(elements["pw-survival-fatigue-numbers"].textContent, "81/100");
    });

    it("shows the wet while there is any, and hides it when dry", () => {
        const { registrations, elements } = load(IDS);
        const seen = [];
        for (const word of [null, "damp", "<b>soaked</b>", null, "wet"]) {
            registrations[0][1](snapshot({ wet: word }), null);
            const row = elements["pw-survival-wet"];
            seen.push(row.hidden ? null : elements["pw-survival-wet-word"].textContent);
        }
        assert.deepEqual(seen, [null, "damp", "<b>soaked</b>", null, "wet"]);
    });

    it("hides the wet when the snapshot has none, and keeps the warmth", () => {
        const { registrations, elements } = load(IDS);
        const snap = snapshot();
        delete snap.wet;
        registrations[0][1](snap, null);
        assert.equal(elements["pw-survival-wet"].hidden, true);
        assert.equal(elements["pw-survival-warmth"].hidden, false);
        assert.equal(elements["pw-survival-warmth-word"].textContent, "chilly");
    });

    it("writes the rest on an older page, without the wet's row", () => {
        const { registrations, elements } = load(IDS.filter((id) => !id.includes("-wet")));
        registrations[0][1](snapshot(), null);
        assert.equal(elements["pw-survival-fatigue-numbers"].textContent, "81/100");
        assert.equal(elements["pw-survival-warmth-word"].textContent, "chilly");
    });

    it("registers nothing on a page without the panel", () => {
        const { registrations } = load([]);
        assert.deepEqual(registrations, []);
    });
});

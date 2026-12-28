"""
Tests for the webclient page template (webclient decomposition W3.1, WC2/WC3;
W3.2 for the stylesheet order, landmarks and panel buttons).

Each class names the bug it pressures:

    TestPageRenders        /webclient/ is still served by Evennia's own
                           templates (the override is not picked up), or the
                           page errors.
    TestNoExternalHosts    a script, stylesheet or icon is loaded from another
                           host -- a CDN line copied back from upstream, or a
                           commented-out one (the browser ignores it, but it
                           is one uncomment away from shipping).
    TestVendoredJquery     the vendored jQuery is swapped or edited without
                           the pin moving with it, or its MIT notice is lost.
    TestStaticRefsExist    a src/href names a static file that no finder can
                           serve: a typo, or a plugin Evennia moved.
    TestScriptOrder        the plugins load in an order that breaks them:
                           default_in claims every keydown, so history after
                           it loses the arrow keys; default_out claims every
                           text and unknown command, so anything after it
                           never sees a message.
    TestSkeleton           the DOM no longer matches what Evennia's plugins
                           look up by id, #messagewindow's grandparent is
                           not <main> (default_out scrolls the grandparent),
                           or the `connecting` block is given content while
                           the stylesheet hides its box (visual pass OQ-V4).
    TestStylesheetOrder    the project stylesheet loads before Evennia's, so
                           Evennia's stock rules (the black .out, the fixed
                           #input) win again.
    TestAlphaMark          the ALPHA mark leaves the title (the page's name
                           no longer reads "... Alpha") or is written in
                           capitals, which some screen readers spell out
                           letter by letter (visual pass V1.2, lock 1A).
    TestGaugeMarkup        a gauge's numbers and description leave their
                           shared value span, change order, or lose the space
                           between them (visual pass V1.3 fix, lock A).
    TestCommandLineMarkup  the send button's name stops being the word "Send"
                           in its own hidden span, or the field loses its
                           label or placeholder (visual pass V1.4, 1A, 3A).
    TestLandmarks          a side panel loses its label, Tab no longer
                           reaches input, panels and text in that order, or
                           a panel button stops naming the panel it opens.
    TestLayoutScript       layout.js turns into a plugin; loaded after
                           default_out, it would never see an event.
    TestStateScript        pw_state.js stops registering as a plugin, or its
                           domain list drifts from world.client_state.DOMAINS:
                           a domain the server adds and the client does not
                           claim falls through to default_out's unescaped
                           "Error or Unhandled event" line (W4.3). Its
                           behaviour is tested in Node: tests/js/.
    TestMessageLog         the text area stops being a polite log, or a
                           second live region appears, so a screen reader
                           hears a panel or the text twice (W6.1 lock 1,
                           WC14).
    TestRoomListsToggle    the *room lists in text* toggle leaves the room
                           panel, loses its label, sits between the lists,
                           or carries a state in the markup that the script
                           sets from the layout and the store (W6.1 lock 6,
                           WC4).
    TestTextTabs           the tabs that filter the text (W6.2) lose their
                           order, their place between the panels and the
                           text, the markup's start on All (lock 6A), the
                           panel they control, or their hidden unread marks
                           (5B); or the text panel stops being named by the
                           selected tab.
    TestTabsScript         pw_tabs.js stops registering as a plugin, or
                           writes markup itself. Its behaviour is tested in
                           Node: tests/js/test_pw_tabs.js.
"""

import hashlib
import re
from html.parser import HTMLParser
from pathlib import Path

from django.conf import settings
from django.contrib.staticfiles import finders
from django.test import Client
from evennia.utils.test_resources import EvenniaTest

REPO = Path(settings.GAME_DIR)
JQUERY = "polishedworld/vendor/jquery-3.7.1.min.js"
JQUERY_LICENSE = "polishedworld/vendor/jquery-3.7.1.LICENSE.txt"
# sha256 of jquery.min.js from the npm tarball jquery@3.7.1, whose sha512
# matched the registry's dist.integrity (2026-11-06). Base64 form, as the
# SRI string code.jquery.com publishes: sha256-/JqT3SQfawRcv/BIHPThkBvs0OEvtFFmqPF/lYI/Cxo=
JQUERY_SHA256 = "fc9a93dd241f6b045cbff0481cf4e1901becd0e12fb45166a8f17f95823f0b1a"

EXPECTED_SCRIPTS = [
    JQUERY,
    "webclient/js/evennia.js",
    "webclient/js/webclient_gui.js",
    # Project plugins: after webclient_gui.js (which defines plugin_handler),
    # before default_out, which claims every unknown command (W4.3).
    "polishedworld/js/pw_state.js",
    # The text router (W5.4, WC4): claims the room_contents lines the room
    # panel already shows, so it too must come before default_out.
    "polishedworld/js/pw_text.js",
    # The tab router (W6.2): tags each line it lets through with its tab's
    # class and claims none, so it comes after pw_text.js (lines that one
    # hides never reach a tab) and before default_out, which writes them.
    "polishedworld/js/pw_tabs.js",
    "webclient/js/plugins/history.js",
    "webclient/js/plugins/default_in.js",
    "webclient/js/plugins/default_out.js",
    # Not a plugin (TestLayoutScript): opens and closes the panels below the
    # breakpoint, so its place after default_out costs nothing (W3.2).
    "polishedworld/js/layout.js",
    # Not a plugin (TestGaugeScript): the one bar rule, a global the panel
    # renderers read when they run, so it comes before them (W5.2, lock 2B).
    "polishedworld/js/pw_gauge.js",
    # Not a plugin either (TestCharScript): a renderer that registers with
    # pw_state.on, so it only has to come after pw_state.js (W5.1).
    "polishedworld/js/pw_char.js",
    # The survival panel's renderer, the same kind as pw_char.js (W5.2).
    "polishedworld/js/pw_survival.js",
    # The world panel's renderer, the same kind again (W5.3).
    "polishedworld/js/pw_world.js",
    # The location panel's renderer, the second on room (W5.4).
    "polishedworld/js/pw_room.js",
    # The inventory panel's renderer, the second on char (W7.1).
    "polishedworld/js/pw_inventory.js",
]

EXPECTED_STYLESHEETS = [
    "webclient/css/webclient.css",  # Evennia's, kept for the color-NNN classes
    "polishedworld/css/webclient.css",  # the project's, overrides by source order
]

PANEL_LABELS = {
    "pw-panel-left": "Character and survival",
    "pw-panel-right": "World and location",
}
LAYOUT_JS = "polishedworld/js/layout.js"
STATE_JS = "polishedworld/js/pw_state.js"
CHAR_JS = "polishedworld/js/pw_char.js"
GAUGE_JS = "polishedworld/js/pw_gauge.js"
SURVIVAL_JS = "polishedworld/js/pw_survival.js"
WORLD_JS = "polishedworld/js/pw_world.js"
TEXT_JS = "polishedworld/js/pw_text.js"
ROOM_JS = "polishedworld/js/pw_room.js"
TABS_JS = "polishedworld/js/pw_tabs.js"
INVENTORY_JS = "polishedworld/js/pw_inventory.js"
# The tabs, in order (W6.2 lock 1A). A literal, as CHAR_IDS (W-z);
# tests/js/test_pw_tabs.js and tests/test_webclient_theme.py hold the same.
TABS = (("all", "All"), ("channels", "Channels"), ("talk", "Talk"))
FIGURE = "polishedworld/characters/body/body_base.png"
# The ids pw_char.js writes to. A literal list, not one read from the script,
# so an empty list in the script cannot make these tests pass (W-z);
# tests/js/test_pw_char.js holds the same list for the script's side.
CHAR_IDS = (
    "pw-char",
    "pw-char-name",
    "pw-char-figure",
    "pw-char-health",
    "pw-char-health-numbers",
    "pw-char-health-desc",
    "pw-char-health-bar",
    "pw-char-enc",
    "pw-char-locations",
)
# The hit locations' table (Character Panel CL-T4): seven rows, always
# (CLD3 (1)), each a row header and two cells. The count is a literal, as
# tests/js/test_pw_char.js has it.
LOCATION_ROWS = 7
LOCATION_IDS = tuple(
    "pw-char-loc-%d%s" % (i, part)
    for i in range(LOCATION_ROWS)
    for part in ("", "-name", "-numbers", "-word")
)
CHAR_IDS += LOCATION_IDS
# The figure's seven zones (Character Panel CL-T5a), one per location key in
# body.LOCATIONS' order; TestCharScript holds this literal to the server's,
# and tests/js/test_pw_char.js holds the same.
ZONES = ("head", "chest", "abdomen", "right_arm", "left_arm", "right_leg", "left_leg")
ZONE_IDS = ("pw-char-zones",) + tuple("pw-char-zone-%s" % key for key in ZONES)
CHAR_IDS += ZONE_IDS
# The key under the table (Character Panel CL-T5b): the script hides and
# shows it with the zones, and writes nothing else into it.
CHAR_IDS += ("pw-char-key",)
# The Active states list under the key (Character Panel CL-T6): the script
# hides and shows its row and writes the chips into its list.
CHAR_IDS += ("pw-char-states", "pw-char-states-list")
# Hero Points (Character Panel CL-T7): the script hides and shows the block,
# writes the numbers and marks the squares.
CHAR_IDS += ("pw-char-combat", "pw-char-hero-numbers", "pw-char-hero-squares")
# Combat Actions (Character Panel CL-T9): the script hides and shows each row
# and the block (STOPP 0 choice 3), writes the number and writes the squares,
# one for each action (choice 1).
CHAR_IDS += ("pw-char-hero", "pw-char-ca", "pw-char-ca-numbers", "pw-char-ca-squares")
# The key's words, the Art Style Guide's (§6), in the levels' order. A
# literal (W-z): the page must say them, and the figure's alt says the same,
# lower-cased (TestCharPanel.test_alt_says_the_keys_words).
KEY_WORDS = ("Intact", "Minor Wound", "Serious Wound", "Major Wound")
# The ids pw_survival.js writes to (W5.2). Literal for the same reason;
# tests/js/test_pw_survival.js holds the same list.
SURVIVAL_IDS = (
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
)
# The ids pw_world.js writes to (W5.3). Literal for the same reason;
# tests/js/test_pw_world.js holds the same list.
WORLD_IDS = (
    "pw-world",
    "pw-world-date",
    "pw-world-date-value",
    "pw-world-time",
    "pw-world-time-value",
    "pw-world-season",
    "pw-world-season-value",
    "pw-world-weather",
    "pw-world-weather-value",
)
# The panel's rows and their labels, which are the `time` command's
# (commands/world_commands.py time_lines), in its order (WC1).
WORLD_ROWS = (("date", "Date"), ("time", "Time"), ("season", "Season"), ("weather", "Weather"))
# The ids pw_room.js writes to (W5.4). Literal for the same reason;
# tests/js/test_pw_room.js holds the same list.
ROOM_IDS = (
    "pw-room",
    "pw-room-name",
    "pw-room-exits",
    "pw-room-exits-list",
    "pw-room-characters",
    "pw-room-characters-list",
    "pw-room-things",
    "pw-room-things-list",
)
# The header's banner (visual pass V3.4), written by pw_world.js; the same id
# is in tests/js/test_pw_world.js BANNER.
BANNER_ID = "pw-banner"
# The room-lists toggle (W6.1 lock 6); the same id is in tests/js/test_pw_text.js.
TOGGLE_ID = "pw-room-lists-in-text"
# The panel's list rows and their labels, which are look's
# (evennia get_display_exits, typeclasses/rooms.py), in look's order (WC1).
ROOM_ROWS = (("exits", "Exits"), ("characters", "Characters"), ("things", "You see"))
# The ids pw_inventory.js writes (W7.1); the same list is in
# tests/js/test_pw_inventory.js.
INVENTORY_IDS = (
    "pw-inventory",
    "pw-inventory-carried",
    "pw-inventory-carried-list",
    "pw-inventory-worn",
    "pw-inventory-worn-list",
)
# The panel's rows and labels, in `inventory`'s order: carried, then worn
# (contrib clothing.py:668-688; W7.1 lock 4).
INVENTORY_ROWS = (("carried", "Carrying"), ("worn", "Wearing"))
# Every markup sink a renderer must not write (Rev 5 (d)).
MARKUP_SINKS = ("innerHTML", "outerHTML", "insertAdjacentHTML", "document.write")

# Any src= or href= whose value starts with a scheme or is protocol-relative.
# Run over the raw page, comments included.
EXTERNAL = re.compile(r"""(?:src|href)\s*=\s*["']?\s*(?:[a-z][a-z0-9+.-]*:|//)""", re.I)


class _Collector(HTMLParser):
    """Collects every tag's attributes, the ids around it, and the ancestor chain of every id."""

    VOID = {"meta", "link", "br", "img", "input", "hr"}

    def __init__(self):
        super().__init__()
        self.stack = []
        self.tags = []  # (tag, attrs dict)
        self.within = []  # per tag in self.tags: the ids of its ancestors
        self.ancestors = {}  # id -> list of ancestor tags, nearest first

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags.append((tag, attrs))
        self.within.append([a["id"] for _, a in self.stack if a.get("id")])
        if "id" in attrs:
            self.ancestors[attrs["id"]] = [t for t, _ in reversed(self.stack)]
        if tag not in self.VOID:
            self.stack.append((tag, attrs))

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break


def _static_path(url):
    """'/static/x/y.js' -> 'x/y.js'; None for anything not under STATIC_URL."""
    if url and url.startswith(settings.STATIC_URL):
        return url[len(settings.STATIC_URL):]
    return None


class _PageTest(EvenniaTest):
    def setUp(self):
        super().setUp()
        self.response = Client().get("/webclient/")
        self.html = self.response.content.decode("utf-8")
        self.page = _Collector()
        self.page.feed(self.html)

    def refs(self):
        """Every src/href value on the page, from parsed tags."""
        out = []
        for _tag, attrs in self.page.tags:
            for key in ("src", "href"):
                if attrs.get(key):
                    out.append(attrs[key])
        return out


class TestPageRenders(_PageTest):
    def test_status_200(self):
        self.assertEqual(self.response.status_code, 200)

    def test_project_templates_are_used(self):
        origins = {t.name: str(t.origin.name) for t in self.response.templates}
        game_templates = str(REPO / "web" / "templates")
        for name in ("webclient.html", "webclient/base.html"):
            self.assertIn(name, origins)
            self.assertTrue(
                origins[name].startswith(game_templates),
                f"{name} rendered from {origins[name]}, not the project's copy",
            )


class TestNoExternalHosts(_PageTest):
    def test_no_src_or_href_leaves_the_host(self):
        hits = EXTERNAL.findall(self.html)
        self.assertEqual(hits, [], f"external references on /webclient/: {hits}")

    def test_the_check_sees_the_page_refs(self):
        # Receipt that the check above ran against real attributes: the page
        # has its scripts and stylesheet, all local.
        refs = self.refs()
        self.assertGreaterEqual(len(refs), len(EXPECTED_SCRIPTS) + 1)
        for ref in refs:
            self.assertTrue(ref.startswith("/"), ref)
            self.assertFalse(ref.startswith("//"), ref)


class TestVendoredJquery(EvenniaTest):
    def test_hash_matches_pin(self):
        path = REPO / "web" / "static" / JQUERY
        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), JQUERY_SHA256)

    def test_mit_notice_kept(self):
        text = (REPO / "web" / "static" / JQUERY_LICENSE).read_text(encoding="utf-8")
        self.assertIn("OpenJS Foundation", text)
        self.assertIn("Permission is hereby granted, free of charge", text)


class TestStaticRefsExist(_PageTest):
    def test_every_static_ref_is_findable(self):
        static_refs = [p for p in map(_static_path, self.refs()) if p]
        self.assertGreaterEqual(len(static_refs), len(EXPECTED_SCRIPTS) + 1)
        missing = [p for p in static_refs if not finders.find(p)]
        self.assertEqual(missing, [])


class TestScriptOrder(_PageTest):
    def test_scripts_in_load_bearing_order(self):
        srcs = [_static_path(a["src"]) for t, a in self.page.tags if t == "script" and a.get("src")]
        self.assertEqual(srcs, EXPECTED_SCRIPTS)


class TestSkeleton(_PageTest):
    def test_connecting_block_is_empty(self):
        # The stylesheet hides #connecting (visual pass OQ-V4; theme test
        # test_connecting_box_is_hidden). That is safe only while the block
        # renders nothing: a connect message written into it would be
        # invisible. Whoever fills the block meets this test first.
        box = re.search(r'<div id="connecting">(.*?)</div>', self.html, re.S)
        self.assertIsNotNone(box)
        self.assertEqual(box.group(1).strip(), "")

    def test_ids_evennia_plugins_look_up(self):
        for element_id in ("messagewindow", "inputfield", "inputsend", "prompt", "clientwrapper"):
            self.assertIn(element_id, self.page.ancestors, element_id)

    def test_messagewindow_grandparent_is_main(self):
        ancestors = self.page.ancestors["messagewindow"]
        self.assertEqual(ancestors[1], "main", ancestors)

    def test_two_side_panels(self):
        asides = [a.get("id") for t, a in self.page.tags if t == "aside"]
        self.assertEqual(asides, ["pw-panel-left", "pw-panel-right"])


class TestStylesheetOrder(_PageTest):
    def test_project_stylesheet_after_evennias(self):
        hrefs = [
            _static_path(a["href"])
            for t, a in self.page.tags
            if t == "link" and a.get("rel") == "stylesheet"
        ]
        self.assertEqual(hrefs, EXPECTED_STYLESHEETS)


class TestAlphaMark(_PageTest):
    def test_alpha_is_a_word_inside_the_title(self):
        # Inside the title, so the page's name reads "PolishedWorld Alpha";
        # written "Alpha", so speech says the word -- the stylesheet shows it
        # in capitals (visual pass V1.2, lock 1A).
        title = re.search(r'<p class="pw-title">(.*?)</p>', self.html, re.S)
        self.assertIsNotNone(title)
        self.assertRegex(title.group(1), r'^\S.*<span class="pw-alpha">Alpha</span>$')


class TestBannerMarkup(_PageTest):
    """
    The banner (visual pass V3.4): an empty element in the header after the
    title and before the drawer buttons, so the title's auto margin puts it
    at the right end (lock 2) and nothing in it is read or focused (WC14).
    """

    def _index(self, element_id):
        for i, (_tag, attrs) in enumerate(self.page.tags):
            if attrs.get("id") == element_id:
                return i
        self.fail("not on the page: #%s" % element_id)

    def test_in_the_header_between_title_and_buttons(self):
        i = self._index(BANNER_ID)
        self.assertIn("pw-header", self.page.within[i])
        title = next(n for n, (_t, a) in enumerate(self.page.tags) if a.get("class") == "pw-title")
        button = next(n for n, (_t, a) in enumerate(self.page.tags) if a.get("class") == "pw-panel-button")
        self.assertTrue(title < i < button, (title, i, button))

    def test_empty_and_not_announced(self):
        self.assertRegex(self.html, r'<div id="%s" class="pw-banner"></div>' % BANNER_ID)


class TestGaugeMarkup(_PageTest):
    GAUGES = ("pw-char-health", "pw-survival-hunger", "pw-survival-thirst", "pw-survival-fatigue")

    def test_value_span_holds_numbers_then_description(self):
        for gauge in self.GAUGES:
            with self.subTest(gauge=gauge):
                pattern = (
                    r'<p id="%(g)s" class="pw-gauge" hidden>\s*'
                    r'<span class="pw-gauge-label">[A-Z][a-z]+</span>\s*'
                    r'<span class="pw-gauge-value">'
                    r'<span id="%(g)s-numbers" class="pw-gauge-numbers"></span> '
                    r'<span id="%(g)s-desc" class="pw-gauge-desc"></span>'
                    r'</span>\s*<span class="pw-bar"'
                ) % {"g": gauge}
                self.assertIsNotNone(re.search(pattern, self.html), gauge)


class TestCommandLineMarkup(_PageTest):
    def test_send_is_named_by_a_hidden_word(self):
        self.assertIn(
            '<button id="inputsend" type="button"><span class="pw-visually-hidden">Send</span></button>',
            self.html,
        )

    def test_field_keeps_its_label_and_has_a_placeholder(self):
        self.assertIn(
            '<textarea id="inputfield" aria-label="Command" placeholder="Type a command"></textarea>',
            self.html,
        )


class TestLandmarks(_PageTest):
    def _index(self, predicate, what):
        for i, (tag, attrs) in enumerate(self.page.tags):
            if predicate(tag, attrs):
                return i
        self.fail("not on the page: %s" % what)

    def test_panel_labels(self):
        labels = {a.get("id"): a.get("aria-label") for t, a in self.page.tags if t == "aside"}
        self.assertEqual(labels, PANEL_LABELS)

    def test_tab_order_input_then_panels_then_text(self):
        inputfield = self._index(lambda t, a: a.get("id") == "inputfield", "#inputfield")
        send = self._index(lambda t, a: a.get("id") == "inputsend", "#inputsend")
        first_aside = self._index(lambda t, a: t == "aside", "<aside>")
        main = self._index(lambda t, a: t == "main", "<main>")
        self.assertLess(inputfield, send)
        self.assertLess(send, first_aside)
        self.assertLess(first_aside, main)

    def test_no_positive_tabindex(self):
        for tag, attrs in self.page.tags:
            if "tabindex" in attrs:
                self.assertLessEqual(int(attrs["tabindex"]), 0, (tag, attrs))

    def test_panel_buttons_control_the_panels(self):
        # The text tabs control #main-sub (TestTextTabs); this test is about
        # the drawer buttons only, which carry the class layout.js reads.
        buttons = [
            a for t, a in self.page.tags
            if t == "button" and a.get("aria-controls") and a.get("class") == "pw-panel-button"
        ]
        self.assertEqual(sorted(a["aria-controls"] for a in buttons), sorted(PANEL_LABELS))
        for attrs in buttons:
            self.assertEqual(attrs.get("type"), "button", attrs)
            self.assertEqual(attrs.get("aria-expanded"), "false", attrs)


class TestLayoutScript(EvenniaTest):
    def test_not_a_plugin(self):
        path = finders.find(LAYOUT_JS)
        self.assertIsNotNone(path, LAYOUT_JS)
        self.assertNotIn("plugin_handler", Path(path).read_text(encoding="utf-8"))


class TestStateScript(EvenniaTest):
    def setUp(self):
        super().setUp()
        path = finders.find(STATE_JS)
        self.assertIsNotNone(path, STATE_JS)
        self.source = Path(path).read_text(encoding="utf-8")

    def test_registers_as_plugin(self):
        self.assertIn('plugin_handler.add("pw_state", pw_state)', self.source)

    def test_domains_match_the_server(self):
        from world.client_state import DOMAINS

        found = re.findall(r"^\s*var DOMAINS = \[([^\]]*)\];", self.source, re.M)
        self.assertEqual(len(found), 1, "one DOMAINS literal in %s" % STATE_JS)
        names = re.findall(r'"([a-z_]+)"', found[0])
        self.assertEqual(tuple(names), DOMAINS)


class TestCharScript(EvenniaTest):
    """
    pw_char.js is a renderer, not a plugin: registering with plugin_handler
    would put it in the onUnknownCmd chain beside pw_state. It writes the
    snapshot as text only (Rev 5 (d)): a character name can hold markup.
    """

    def setUp(self):
        super().setUp()
        path = finders.find(CHAR_JS)
        self.assertIsNotNone(path, CHAR_JS)
        self.source = Path(path).read_text(encoding="utf-8")

    def test_not_a_plugin(self):
        self.assertNotIn("plugin_handler", self.source)

    def test_registers_for_char(self):
        # The call, not the bare name: the header comment names it too (W-g).
        self.assertIn('pw_state.on("char", function', self.source)

    def test_level_words_match_the_server(self):
        # The table's words are `status`' own (Character Panel CL-T4, STOPP 0
        # choice B): the script's copy is held to wounds.LEVEL_WORDS here, as
        # TestStateScript holds DOMAINS, so the two cannot drift apart.
        from world.wounds import LEVEL_WORDS

        found = re.findall(r"^\s*var LEVEL_WORDS = \{([^}]*)\};", self.source, re.M)
        self.assertEqual(len(found), 1, "one LEVEL_WORDS literal in %s" % CHAR_JS)
        words = dict(re.findall(r'([a-z_]+): "([^"]*)"', found[0]))
        self.assertEqual(words, LEVEL_WORDS)

    def test_bleeding_and_tended_are_the_servers_words(self):
        # The row says a clock and a First Aid mark as `status` does
        # (Character Panel CL-T6, STOPP 0 choice 2); the snapshot sends them
        # as true or false, so the script keeps the words, held here to
        # wounds.BLEEDING and wounds.TENDED.
        from world.wounds import BLEEDING, TENDED

        for name, word in (("BLEEDING", BLEEDING), ("TENDED", TENDED)):
            with self.subTest(name=name):
                found = re.findall(r'^\s*var %s = "([^"]*)";' % name, self.source, re.M)
                self.assertEqual(found, [word])

    def test_never_writes_markup(self):
        for sink in ("innerHTML", "outerHTML", "insertAdjacentHTML", "document.write"):
            self.assertNotIn(sink, self.source, sink)

    def test_zones_are_the_servers_locations(self):
        # The page knows the seven keys, since each mask is named by one
        # (CL-T5a, STOPP 0 choice 4); the script knows none. A key the
        # server adds or renames would leave a limb without a colour.
        from world.body import LOCATIONS

        self.assertEqual(ZONES, tuple(LOCATIONS))


class TestCharPanel(_PageTest):
    """
    The character panel's markup (W5.1, WC10, WC12, WC14): it sits in the
    left panel, holds every id the renderer writes, shows the figure at a
    whole factor with words in its alt, and nothing in a panel is a live
    region, so a gauge change never interrupts the text being read. The key
    (Character Panel CL-T5b) names the four levels in their order with the
    guide's words, its swatches hidden from a screen reader, and the
    figure's alt says the same words.
    """

    def _index(self, element_id):
        for i, (_tag, attrs) in enumerate(self.page.tags):
            if attrs.get("id") == element_id:
                return i
        self.fail("not on the page: #%s" % element_id)

    def test_every_id_the_renderer_writes(self):
        for element_id in CHAR_IDS:
            self._index(element_id)

    def test_inside_the_left_panel(self):
        for element_id in CHAR_IDS:
            i = self._index(element_id)
            self.assertIn("pw-panel-left", self.page.within[i], element_id)

    def test_section_named_by_its_heading(self):
        tag, attrs = self.page.tags[self._index("pw-char")]
        self.assertEqual(tag, "section")
        self.assertEqual(attrs.get("aria-labelledby"), "pw-char-name")

    def test_figure_has_words(self):
        tag, attrs = self.page.tags[self._index("pw-char-figure")]
        self.assertEqual(tag, "img")
        self.assertTrue((attrs.get("alt") or "").strip(), attrs)
        self.assertEqual(_static_path(attrs.get("src")), FIGURE)

    def test_figure_at_four_times_native(self):
        with open(finders.find(FIGURE), "rb") as png:
            header = png.read(24)
        self.assertEqual(header[12:16], b"IHDR")
        width = int.from_bytes(header[16:20], "big")
        height = int.from_bytes(header[20:24], "big")
        _tag, attrs = self.page.tags[self._index("pw-char-figure")]
        self.assertEqual((int(attrs["width"]), int(attrs["height"])), (4 * width, 4 * height))

    def test_bar_is_hidden_from_screen_readers(self):
        # The fill sits in its track; the track hides both, since the text
        # beside it already says everything the bar shows (WC14).
        i = self._index("pw-char-health-bar")
        track_tag, track = self.page.tags[i - 1]
        self.assertEqual((track_tag, track.get("class")), ("span", "pw-bar"))
        self.assertEqual(track.get("aria-hidden"), "true", track)

    def test_table_under_the_figure_before_health(self):
        # OQ-CL5, closed at CL-T4's STOPP 0: under the figure at every width.
        # Beside it a row would have 96 px in the 17rem column, 144 in the
        # drawer.
        figure = self._index("pw-char-figure")
        table = self._index("pw-char-locations")
        self.assertLess(figure, table)
        self.assertLess(table, self._index("pw-char-health"))
        self.assertEqual(self.page.tags[table][0], "table")

    def test_table_starts_hidden(self):
        # Until a snapshot with locations comes: an older server sends none.
        self.assertIn("hidden", self.page.tags[self._index("pw-char-locations")][1])

    def test_table_named_by_its_caption(self):
        self.assertRegex(
            self.html, r'<table id="pw-char-locations"[^>]*>\s*<caption>Hit locations</caption>'
        )

    def test_each_row_a_header_and_two_cells(self):
        for i in range(LOCATION_ROWS):
            pattern = (r'<tr id="pw-char-loc-%d">\s*'
                       r'<th id="pw-char-loc-%d-name" scope="row"></th>\s*'
                       r'<td id="pw-char-loc-%d-numbers" class="pw-loc-numbers"></td>\s*'
                       r'<td id="pw-char-loc-%d-word" class="pw-loc-word"></td>\s*'
                       r'</tr>' % (i, i, i, i))
            self.assertRegex(self.html, pattern, i)

    def test_zones_lie_over_the_figure(self):
        # The figure and its zones share a box; the zones come after the
        # image, so they are painted over it, and before the table. The box
        # is decoration to a screen reader: the figure's alt says it.
        zones = "".join(r'<span id="pw-char-zone-%s" class="pw-zone"></span>\s*' % key for key in ZONES)
        pattern = (r'<div class="pw-figure-box">\s*'
                   r'<img id="pw-char-figure" [^>]*>\s*'
                   r'<div id="pw-char-zones" class="pw-zones" aria-hidden="true" hidden>\s*'
                   + zones + r'</div>\s*</div>\s*<table id="pw-char-locations"')
        self.assertRegex(self.html, pattern)

    def test_zones_start_hidden(self):
        # Until a snapshot with locations comes, the figure is untinted.
        self.assertIn("hidden", self.page.tags[self._index("pw-char-zones")][1])

    def _key(self):
        """The key's items as (level, word), each a swatch and a word."""
        found = re.findall(r'<ul id="pw-char-key" class="pw-key" hidden>(.*?)</ul>', self.html, re.S)
        self.assertEqual(len(found), 1, "one key, hidden")
        items = re.findall(
            r'<li><span class="pw-key-swatch" data-level="([a-z]+)" aria-hidden="true"></span>'
            r'\s*([^<]*?)\s*</li>', found[0])
        self.assertEqual(len(items), found[0].count("<li"), "every item a swatch and a word")
        return items

    def test_key_under_the_table_before_health(self):
        # Under the table, as the decomposition and the reference have it.
        key = self._index("pw-char-key")
        self.assertLess(self._index("pw-char-locations"), key)
        self.assertLess(key, self._index("pw-char-health"))
        self.assertEqual(self.page.tags[key][0], "ul")

    def test_key_starts_hidden(self):
        # With the zones: a key for colours no limb carries says nothing.
        self.assertIn("hidden", self.page.tags[self._index("pw-char-key")][1])

    def test_states_under_the_key_before_health(self):
        # Under the key, as the decomposition has it (CL-T6).
        states = self._index("pw-char-states")
        self.assertLess(self._index("pw-char-key"), states)
        self.assertLess(states, self._index("pw-char-health"))

    def test_states_start_hidden(self):
        # Until a snapshot gives a chip: the list is never shown empty.
        self.assertIn("hidden", self.page.tags[self._index("pw-char-states")][1])

    def test_states_named_by_their_label_and_empty(self):
        # The label names the list for a screen reader; the chips are the
        # script's, so the page's list is empty.
        self.assertRegex(
            self.html,
            r'<div id="pw-char-states" class="pw-states" hidden>\s*'
            r'<span id="pw-char-states-label" class="pw-states-label">Active states</span>\s*'
            r'<ul id="pw-char-states-list" class="pw-states-list" '
            r'aria-labelledby="pw-char-states-label"></ul>\s*</div>',
        )

    def test_hero_points_last_in_the_panel(self):
        # CL-T7, STOPP 0 choice 2: after the encumbrance line, the panel's
        # last block, as the reference's combat resources stand last before
        # Survival.
        combat = self._index("pw-char-combat")
        self.assertLess(self._index("pw-char-enc"), combat)
        self.assertRegex(self.html, re.compile(
            r'<div id="pw-char-combat"[^>]*>.*?</div>\s*</section>\s*'
            r'<section id="pw-survival"', re.S))

    def test_hero_points_start_hidden(self):
        # Until a snapshot with the field: an older server sends none.
        self.assertIn("hidden", self.page.tags[self._index("pw-char-combat")][1])

    def test_hero_points_row_says_its_words_and_hides_its_squares(self):
        # The label is the book's term and Art Style Guide §6's; the number
        # is the script's; the squares repeat it and are hidden from a
        # screen reader (§7). The row hides on its own since CL-T9 (STOPP 0
        # choice 3), and stands last in the block.
        self.assertRegex(
            self.html,
            r'<p id="pw-char-hero" class="pw-resource" hidden>\s*'
            r'<span class="pw-resource-label">Hero Points</span>\s*'
            r'<span id="pw-char-hero-numbers" class="pw-resource-numbers"></span>\s*'
            r'<span id="pw-char-hero-squares" class="pw-squares" aria-hidden="true">'
            r'(?:<span class="pw-square"></span>)+</span>\s*</p>\s*</div>',
        )

    def test_combat_actions_above_hero_points_in_the_block(self):
        # CL-T9: the row joins the block above the Hero Points, as the
        # reference's *Stridsresurser* has it (Rev 9's note at the task).
        self.assertRegex(self.html, re.compile(
            r'<div id="pw-char-combat" class="pw-combat" hidden>\s*'
            r'<p id="pw-char-ca" class="pw-resource" hidden>.*?</p>\s*'
            r'<p id="pw-char-hero" class="pw-resource" hidden>', re.S))

    def test_combat_actions_row_says_its_words_and_leaves_the_squares_to_the_script(self):
        # The label is the book's term and Art Style Guide §6's; the number
        # and the squares are the script's, written by count (STOPP 0 choice
        # 1: the rule has no ceiling), so the page's box is empty and hidden
        # from a screen reader (§7).
        self.assertRegex(
            self.html,
            r'<p id="pw-char-ca" class="pw-resource" hidden>\s*'
            r'<span class="pw-resource-label">Combat Actions</span>\s*'
            r'<span id="pw-char-ca-numbers" class="pw-resource-numbers"></span>\s*'
            r'<span id="pw-char-ca-squares" class="pw-squares" aria-hidden="true"></span>\s*'
            r'</p>',
        )

    def test_hero_points_a_square_for_each_point_the_cap_allows(self):
        # The squares are the page's (CLD4 (2)); a cap the server changes
        # would leave a point without a square, or a square no point fills.
        from world.hero_points import CAP

        found = re.findall(r'<span id="pw-char-hero-squares"[^>]*>(.*?)</span>\s*</p>',
                           self.html, re.S)
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0].count('<span class="pw-square"></span>'), CAP)
        self.assertEqual(found[0].count("<span"), CAP)

    def test_key_names_the_levels_in_their_order(self):
        # Intact to Major, as the wounds grow (CLM26).
        from world.wounds import INTACT, MAJOR, MINOR, SERIOUS

        self.assertEqual([level for level, _word in self._key()], [INTACT, MINOR, SERIOUS, MAJOR])

    def test_key_says_the_guides_words(self):
        # Art Style Guide §6; the words carry the level, the swatch only
        # reinforces it (§7), so the swatch is hidden from a screen reader.
        from world.wounds import INTACT, MAJOR, MINOR, SERIOUS

        self.assertEqual(dict(self._key()), dict(zip((INTACT, MINOR, SERIOUS, MAJOR), KEY_WORDS)))

    def test_alt_says_the_keys_words(self):
        # The alt says in words what the colours say (CL-T5b, choice 3): the
        # key's word for each level a wound can have, lower-cased. Serious
        # and Major are LEVEL_WORDS', held to the server by TestCharScript;
        # Minor is the script's own.
        from world.wounds import LEVEL_WORDS

        source = _read_static(CHAR_JS)
        found = re.findall(
            r"^\s*var WOUND_WORDS = Object\.assign\(\{([^}]*)\}, LEVEL_WORDS\);", source, re.M)
        self.assertEqual(len(found), 1, "one WOUND_WORDS literal in %s" % CHAR_JS)
        words = dict(LEVEL_WORDS)
        words.update(re.findall(r'([a-z_]+): "([^"]*)"', found[0]))
        key = {level: word.lower() for level, word in self._key() if level != "intact"}
        self.assertEqual(words, key)

    def test_no_live_region_in_the_panels(self):
        for i, (tag, attrs) in enumerate(self.page.tags):
            inside = {"pw-panel-left", "pw-panel-right"} & set(self.page.within[i] + [attrs.get("id")])
            if not inside:
                continue
            self.assertNotIn("aria-live", attrs, (tag, attrs))
            self.assertNotIn(attrs.get("role"), ("log", "status", "alert", "timer", "marquee"), (tag, attrs))


def _read_static(name):
    path = finders.find(name)
    if path is None:
        raise AssertionError("not found: %s" % name)
    return Path(path).read_text(encoding="utf-8")


class TestGaugeScript(EvenniaTest):
    """
    pw_gauge.js holds the one bar rule (W5.2, lock 2B): a library the panel
    renderers read, never a plugin and never a renderer itself. Two copies
    of barWidth would be two knobs for one job, so the rule is defined in
    this file and nowhere else among the project's scripts.
    """

    def setUp(self):
        super().setUp()
        self.source = _read_static(GAUGE_JS)

    def test_not_a_plugin_nor_a_renderer(self):
        self.assertNotIn("plugin_handler", self.source)
        self.assertNotIn("pw_state", self.source)

    def test_bar_rule_defined_once(self):
        js_dir = Path(finders.find(GAUGE_JS)).parent
        owners = sorted(
            p.name for p in js_dir.glob("*.js")
            if "function barWidth" in p.read_text(encoding="utf-8")
        )
        self.assertEqual(owners, ["pw_gauge.js"])

    def test_renderers_read_it(self):
        for name in (CHAR_JS, SURVIVAL_JS):
            self.assertIn("pw_gauge", _read_static(name), name)


class TestSurvivalScript(EvenniaTest):
    """
    pw_survival.js is a renderer like pw_char.js (W5.2): registered with
    pw_state.on, never with plugin_handler; it writes text only, and its
    gauge list is the server's, in the server's order.
    """

    def setUp(self):
        super().setUp()
        self.source = _read_static(SURVIVAL_JS)

    def test_not_a_plugin(self):
        self.assertNotIn("plugin_handler", self.source)

    def test_registers_for_survival(self):
        # The call, not the bare name: the header comment names it too (W-g).
        self.assertIn('pw_state.on("survival", function', self.source)

    def test_never_writes_markup(self):
        for sink in MARKUP_SINKS:
            self.assertNotIn(sink, self.source, sink)

    def test_gauges_match_the_server(self):
        from world.client_state import SURVIVAL_GAUGES

        found = re.findall(r"^\s*var GAUGES = \[([^\]]*)\];", self.source, re.M)
        self.assertEqual(len(found), 1, "one GAUGES literal in %s" % SURVIVAL_JS)
        names = re.findall(r'"([a-z_]+)"', found[0])
        self.assertEqual(tuple(names), SURVIVAL_GAUGES)


class TestSurvivalPanel(_PageTest):
    """
    The survival panel's markup (W5.2, WC12, WC14): its own section in the
    left panel, after the character panel, named by its heading, holding
    every id the renderer writes; each bar is hidden from screen readers
    because the words beside it say the same. TestCharPanel's live-region
    test already covers everything in the left panel.
    """

    def _index(self, element_id):
        for i, (_tag, attrs) in enumerate(self.page.tags):
            if attrs.get("id") == element_id:
                return i
        self.fail("not on the page: #%s" % element_id)

    def test_every_id_the_renderer_writes(self):
        for element_id in SURVIVAL_IDS:
            self._index(element_id)

    def test_inside_the_left_panel_after_the_character(self):
        for element_id in SURVIVAL_IDS:
            i = self._index(element_id)
            self.assertIn("pw-panel-left", self.page.within[i], element_id)
            self.assertNotIn("pw-char", self.page.within[i], element_id)
        self.assertGreater(self._index("pw-survival"), self._index("pw-char"))

    def test_section_named_by_its_heading(self):
        tag, attrs = self.page.tags[self._index("pw-survival")]
        self.assertEqual(tag, "section")
        heading = attrs.get("aria-labelledby")
        self.assertEqual(heading, "pw-survival-title")
        self.assertEqual(self.page.tags[self._index(heading)][0], "h2")

    def test_rows_in_status_order(self):
        rows = [self._index("pw-survival-" + key)
                for key in ("hunger", "thirst", "fatigue", "warmth", "wet")]
        self.assertEqual(rows, sorted(rows))

    def test_warmth_and_wet_are_words_without_numbers_or_bar(self):
        # Cold and Heat TH-T6, Wet WT-T6: `status` prints a word there and no
        # number (KQ6), so the rows have neither, and start hidden as the
        # gauges do.
        for key, label in (("warmth", "Warmth"), ("wet", "Wet")):
            with self.subTest(key=key):
                self.assertRegex(
                    self.html,
                    r'<p id="pw-survival-%s" class="pw-gauge" hidden>\s*'
                    r'<span class="pw-gauge-label">%s</span>\s*'
                    r'<span class="pw-gauge-value">'
                    r'<span id="pw-survival-%s-word" class="pw-gauge-desc"></span></span>\s*</p>'
                    % (key, label, key))

    def test_bars_are_hidden_from_screen_readers(self):
        for key in ("hunger", "thirst", "fatigue"):
            i = self._index("pw-survival-%s-bar" % key)
            track_tag, track = self.page.tags[i - 1]
            self.assertEqual((track_tag, track.get("class")), ("span", "pw-bar"), key)
            self.assertEqual(track.get("aria-hidden"), "true", key)


class TestWorldScript(EvenniaTest):
    """
    pw_world.js is a renderer like pw_survival.js (W5.3): registered with
    pw_state.on for world and for room (the weather row follows the room's
    indoor flag, lock 4A), never with plugin_handler, and it writes text only.
    Its behaviour, the clock included, is tested in Node: tests/js/.
    """

    def setUp(self):
        super().setUp()
        self.source = _read_static(WORLD_JS)

    def test_not_a_plugin(self):
        self.assertNotIn("plugin_handler", self.source)

    def test_registers_for_world_and_room(self):
        # The calls, not the bare names: the header comment names them (W-af).
        self.assertIn('pw_state.on("world", function', self.source)
        self.assertIn('pw_state.on("room", function', self.source)

    def test_never_writes_markup(self):
        for sink in MARKUP_SINKS:
            self.assertNotIn(sink, self.source, sink)


class TestWorldPanel(_PageTest):
    """
    The world panel's markup (W5.3, WC1, WC14): its own section, first in
    the right panel, named by its heading, holding every id the renderer
    writes, one row per line of the `time` command with the command's label.
    TestCharPanel's live-region test already covers the right panel.
    """

    def _index(self, element_id):
        for i, (_tag, attrs) in enumerate(self.page.tags):
            if attrs.get("id") == element_id:
                return i
        self.fail("not on the page: #%s" % element_id)

    def test_every_id_the_renderer_writes(self):
        for element_id in WORLD_IDS:
            self._index(element_id)

    def test_first_in_the_right_panel(self):
        for element_id in WORLD_IDS:
            self.assertIn("pw-panel-right", self.page.within[self._index(element_id)], element_id)
        self.assertEqual(self._index("pw-world"), self._index("pw-panel-right") + 1)

    def test_section_named_by_its_heading(self):
        tag, attrs = self.page.tags[self._index("pw-world")]
        self.assertEqual(tag, "section")
        heading = attrs.get("aria-labelledby")
        self.assertEqual(heading, "pw-world-title")
        self.assertEqual(self.page.tags[self._index(heading)][0], "h2")

    def test_rows_in_the_commands_order(self):
        rows = [self._index("pw-world-" + key) for key, _label in WORLD_ROWS]
        self.assertEqual(rows, sorted(rows))

    def test_rows_carry_the_commands_labels(self):
        for key, label in WORLD_ROWS:
            pattern = (r'<p id="pw-world-%s"[^>]*>\s*<span class="pw-world-label">%s</span>'
                       % (key, label))
            self.assertRegex(self.html, pattern, key)

    def test_rows_start_hidden(self):
        for key, _label in WORLD_ROWS:
            self.assertIn("hidden", self.page.tags[self._index("pw-world-" + key)][1], key)


class TestTextScript(EvenniaTest):
    """
    pw_text.js is a plugin (W5.4, WC4, lock 5C): it decides whether a
    room_contents line reaches default_out, so it is registered with
    plugin_handler (its place before default_out is pinned by
    TestScriptOrder) and writes nothing to the page itself.
    """

    def setUp(self):
        super().setUp()
        self.source = _read_static(TEXT_JS)

    def test_registers_as_plugin(self):
        self.assertIn('plugin_handler.add("pw_text", pw_text)', self.source)

    def test_never_writes_markup(self):
        for sink in MARKUP_SINKS:
            self.assertNotIn(sink, self.source, sink)


class TestRoomScript(EvenniaTest):
    """
    pw_room.js is a renderer like pw_world.js (W5.4): registered with
    pw_state.on for room -- the second renderer there, after pw_world.js --
    never with plugin_handler, and it writes text only. Its behaviour is
    tested in Node: tests/js/test_pw_room.js.
    """

    def setUp(self):
        super().setUp()
        self.source = _read_static(ROOM_JS)

    def test_not_a_plugin(self):
        self.assertNotIn("plugin_handler", self.source)

    def test_registers_for_room(self):
        # The call, not the bare name (W-af).
        self.assertIn('pw_state.on("room", function', self.source)

    def test_never_writes_markup(self):
        for sink in MARKUP_SINKS:
            self.assertNotIn(sink, self.source, sink)


class TestRoomPanel(_PageTest):
    """
    The location panel's markup (W5.4, WC1, WC14): its own section after the
    world panel in the right panel, named by its heading, holding every id
    the renderer writes, one row per list of look with look's label, in
    look's order.
    """

    def _index(self, element_id):
        for i, (_tag, attrs) in enumerate(self.page.tags):
            if attrs.get("id") == element_id:
                return i
        self.fail("not on the page: #%s" % element_id)

    def test_every_id_the_renderer_writes(self):
        for element_id in ROOM_IDS:
            self._index(element_id)

    def test_after_the_world_panel_in_the_right_panel(self):
        for element_id in ROOM_IDS:
            self.assertIn("pw-panel-right", self.page.within[self._index(element_id)], element_id)
            self.assertNotIn("pw-world", self.page.within[self._index(element_id)], element_id)
        last_world = max(self._index(element_id) for element_id in WORLD_IDS)
        self.assertGreater(self._index("pw-room"), last_world)

    def test_section_named_by_its_heading(self):
        tag, attrs = self.page.tags[self._index("pw-room")]
        self.assertEqual(tag, "section")
        heading = attrs.get("aria-labelledby")
        self.assertEqual(heading, "pw-room-title")
        self.assertEqual(self.page.tags[self._index(heading)][0], "h2")
        self.assertRegex(self.html, r'<h2 id="pw-room-title"[^>]*>Location</h2>')

    def test_rows_in_looks_order(self):
        rows = [self._index("pw-room-" + key) for key, _label in ROOM_ROWS]
        self.assertEqual(rows, sorted(rows))
        self.assertLess(self._index("pw-room-name"), rows[0])

    def test_rows_carry_looks_labels(self):
        for key, label in ROOM_ROWS:
            pattern = (r'<div id="pw-room-%s"[^>]*>\s*<span class="pw-room-label">%s</span>\s*'
                       r'<ul id="pw-room-%s-list"' % (key, label, key))
            self.assertRegex(self.html, pattern, key)

    def test_rows_start_hidden(self):
        for element_id in ("pw-room-name",) + tuple("pw-room-" + key for key, _l in ROOM_ROWS):
            self.assertIn("hidden", self.page.tags[self._index(element_id)][1], element_id)


class TestInventoryScript(EvenniaTest):
    """
    pw_inventory.js is a renderer like pw_room.js (W7.1): registered with
    pw_state.on for char -- the second renderer there, after pw_char.js --
    never with plugin_handler, and it writes text only. Its behaviour is
    tested in Node: tests/js/test_pw_inventory.js.
    """

    def setUp(self):
        super().setUp()
        self.source = _read_static(INVENTORY_JS)

    def test_not_a_plugin(self):
        self.assertNotIn("plugin_handler", self.source)

    def test_registers_for_char(self):
        # The call, not the bare name (W-af).
        self.assertIn('pw_state.on("char", function', self.source)

    def test_never_writes_markup(self):
        for sink in MARKUP_SINKS:
            self.assertNotIn(sink, self.source, sink)


class TestInventoryPanel(_PageTest):
    """
    The inventory panel's markup (W7.1, lock 4): its own section, last in the
    left panel, after the survival panel, named by its heading, holding every
    id the renderer writes, one row per list with its label, carried first as
    `inventory` prints it; the rows start hidden until the first char frame.
    TestCharPanel's live-region test already covers the left panel.
    """

    def _index(self, element_id):
        for i, (_tag, attrs) in enumerate(self.page.tags):
            if attrs.get("id") == element_id:
                return i
        self.fail("not on the page: #%s" % element_id)

    def test_every_id_the_renderer_writes(self):
        for element_id in INVENTORY_IDS:
            self._index(element_id)

    def test_last_in_the_left_panel(self):
        for element_id in INVENTORY_IDS:
            within = self.page.within[self._index(element_id)]
            self.assertIn("pw-panel-left", within, element_id)
            self.assertNotIn("pw-survival", within, element_id)
            self.assertNotIn("pw-char", within, element_id)
        before = max(self._index(e) for e in CHAR_IDS + SURVIVAL_IDS)
        self.assertGreater(self._index("pw-inventory"), before)
        last_left = max(i for i, _t in enumerate(self.page.tags)
                        if "pw-panel-left" in self.page.within[i])
        self.assertEqual(last_left, self._index("pw-inventory-worn-list"))

    def test_section_named_by_its_heading(self):
        tag, attrs = self.page.tags[self._index("pw-inventory")]
        self.assertEqual(tag, "section")
        heading = attrs.get("aria-labelledby")
        self.assertEqual(heading, "pw-inventory-title")
        self.assertEqual(self.page.tags[self._index(heading)][0], "h2")
        self.assertRegex(self.html, r'<h2 id="pw-inventory-title"[^>]*>Inventory</h2>')

    def test_rows_in_inventorys_order_with_labels(self):
        rows = [self._index("pw-inventory-" + key) for key, _label in INVENTORY_ROWS]
        self.assertEqual(rows, sorted(rows))
        for key, label in INVENTORY_ROWS:
            pattern = (r'<div id="pw-inventory-%s"[^>]*>\s*<span class="pw-inventory-label">%s</span>\s*'
                       r'<ul id="pw-inventory-%s-list"' % (key, label, key))
            self.assertRegex(self.html, pattern, key)

    def test_rows_start_hidden(self):
        for key, _label in INVENTORY_ROWS:
            element_id = "pw-inventory-" + key
            self.assertIn("hidden", self.page.tags[self._index(element_id)][1], element_id)


class TestMessageLog(_PageTest):
    """
    #messagewindow, the element default_out appends to, is the page's one
    live region: role="log" with aria-live="polite" written out, though the
    role implies it (W6.1 lock 1, WC14). Not <main>, which only scrolls.
    """

    LIVE_ROLES = ("log", "status", "alert", "timer", "marquee")

    def test_log_role_and_polite(self):
        attrs = [a for _t, a in self.page.tags if a.get("id") == "messagewindow"]
        self.assertEqual(len(attrs), 1)
        self.assertEqual((attrs[0].get("role"), attrs[0].get("aria-live")), ("log", "polite"))

    def test_the_only_live_region(self):
        live = [
            a.get("id") or t for t, a in self.page.tags
            if "aria-live" in a or a.get("role") in self.LIVE_ROLES
        ]
        self.assertEqual(live, ["messagewindow"])


class TestRoomListsToggle(_PageTest):
    """
    The *room lists in text* toggle (W6.1 lock 6, WC4): a checkbox in the
    location panel after its lists, named by a <label>; pw_text.js sets its
    checked and disabled state from the breakpoint and the store, so the
    markup carries neither, and it is never hidden.
    """

    def _index(self, element_id):
        for i, (_tag, attrs) in enumerate(self.page.tags):
            if attrs.get("id") == element_id:
                return i
        self.fail("not on the page: #%s" % element_id)

    def test_a_checkbox_in_the_room_panel_after_the_lists(self):
        i = self._index(TOGGLE_ID)
        tag, attrs = self.page.tags[i]
        self.assertEqual((tag, attrs.get("type")), ("input", "checkbox"))
        self.assertIn("pw-room", self.page.within[i])
        self.assertGreater(i, self._index("pw-room-things-list"))

    def test_named_by_its_label(self):
        self.assertRegex(self.html, r'<label for="%s"[^>]*>Room lists in text</label>' % TOGGLE_ID)

    def test_state_left_to_the_script(self):
        _tag, attrs = self.page.tags[self._index(TOGGLE_ID)]
        for name in ("checked", "disabled", "hidden"):
            self.assertNotIn(name, attrs, name)


class TestTextTabs(_PageTest):
    """
    The tabs over the text (W6.2): a tablist after the side panels and
    before <main>, so Tab reaches input, panels, tabs, text; one button per
    tab in TABS order, each controlling #main-sub, the one tab panel; All
    selected in the markup (lock 6A), so the page starts on All even before
    the script runs; and an unread mark per tab, hidden (5B).
    """

    def _index(self, element_id):
        for i, (_tag, attrs) in enumerate(self.page.tags):
            if attrs.get("id") == element_id:
                return i
        self.fail("not on the page: #%s" % element_id)

    def test_tablist_between_the_panels_and_the_text(self):
        i = self._index("pw-tabs")
        tag, attrs = self.page.tags[i]
        self.assertEqual((tag, attrs.get("role"), attrs.get("aria-label")), ("div", "tablist", "Text"))
        self.assertGreater(i, self._index("pw-panel-right"))
        self.assertLess(i, self._index("main"))
        self.assertEqual(self.page.within[i], ["clientwrapper"])

    def test_tabs_in_order_with_their_labels(self):
        tabs = [a.get("id") for _t, a in self.page.tags if a.get("role") == "tab"]
        self.assertEqual(tabs, ["pw-tab-%s" % name for name, _label in TABS])
        for name, label in TABS:
            self.assertRegex(self.html, r'id="pw-tab-%s"[^>]*>%s<' % (name, label))
            self.assertIn("pw-tabs", self.page.within[self._index("pw-tab-" + name)])

    def test_buttons_controlling_the_text_panel(self):
        for name, _label in TABS:
            tag, attrs = self.page.tags[self._index("pw-tab-" + name)]
            self.assertEqual((tag, attrs.get("type"), attrs.get("aria-controls")), ("button", "button", "main-sub"))

    def test_all_selected_in_the_markup(self):
        state = [
            (self.page.tags[self._index("pw-tab-" + name)][1].get("aria-selected"),
             self.page.tags[self._index("pw-tab-" + name)][1].get("tabindex"))
            for name, _label in TABS
        ]
        self.assertEqual(state, [("true", "0"), ("false", "-1"), ("false", "-1")])

    def test_text_panel_named_by_the_selected_tab(self):
        _tag, attrs = self.page.tags[self._index("main-sub")]
        self.assertEqual((attrs.get("role"), attrs.get("aria-labelledby")), ("tabpanel", "pw-tab-all"))

    def test_an_unread_mark_per_tab_hidden(self):
        for name, _label in TABS:
            i = self._index("pw-tab-%s-new" % name)
            tag, attrs = self.page.tags[i]
            self.assertEqual((tag, attrs.get("class")), ("span", "pw-tab-new"))
            self.assertIn("hidden", attrs)
            self.assertIn("pw-tab-" + name, self.page.within[i])
        self.assertRegex(self.html, r'<span id="pw-tab-all-new" class="pw-tab-new" hidden>new</span>')


class TestTabsScript(EvenniaTest):
    """
    pw_tabs.js is a plugin (W6.2): it tags the lines default_out writes, so
    it is registered with plugin_handler (its place is pinned by
    TestScriptOrder) and writes no markup itself; the tabs are in the page.
    """

    def setUp(self):
        super().setUp()
        self.source = _read_static(TABS_JS)

    def test_registers_as_plugin(self):
        self.assertIn('plugin_handler.add("pw_tabs", pw_tabs)', self.source)

    def test_never_writes_markup(self):
        for sink in MARKUP_SINKS:
            self.assertNotIn(sink, self.source, sink)

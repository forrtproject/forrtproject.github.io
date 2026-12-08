"""The Reversals board's static totals match the effects listed (#1248).

reversals/index.html carries the outcome board's totals in HTML (shortcodes/outcome_board.html), so they show
without JavaScript. This recounts the entries as assets/js/site.js counts their chips: a list item after the list
filter with its own spoiler (<details class="spoiler">) is an entry, and its outcome is the first of "not
replicated", "reversed", "mixed" and "replicated" in the first of its spoiler's items that starts "Status:", else
"no status". Each tile's total, and the title's count of effects, must equal the recount. A minified build may leave
out </li>, so a new <li> closes the open one.
"""

import os
import re
from html.parser import HTMLParser

REVERSALS_PAGE = "reversals/index.html"
OUTCOMES = ("replicated", "mixed", "not replicated", "reversed", "no status")
LISTS = ("ul", "ol")


def outcome(status):
    status = status.strip().lower()
    return next((word for word in ("not replicated", "reversed", "mixed", "replicated") if word in status), "no status")


class _Scan(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.after_filter = False
        self.stack = []  # open ul, ol, li and spoiler details, as dicts
        self.counted = dict.fromkeys(OUTCOMES, 0)
        self.tiles = {}
        self.title = None
        self._tile = None
        self._in_many = False
        self._in_title = False

    def _pop(self):
        frame = self.stack.pop()
        if frame["tag"] == "li":
            spoiler = next((f for f in reversed(self.stack) if f["tag"] == "details"), None)
            if spoiler is not None and spoiler["status"] is None:
                text = "".join(frame["text"]).strip()
                if re.match(r"status:", text, re.I):
                    spoiler["status"] = text[len("status:"):]
        elif frame["tag"] == "details" and frame["entry"]:
            self.counted[outcome(frame["status"] or "")] += 1

    def _close(self, tag):
        if any(f["tag"] == tag for f in self.stack):
            while self.stack:
                if self.stack[-1]["tag"] == tag:
                    self._pop()
                    return
                self._pop()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        classes = (attrs.get("class") or "").split()
        if "list-filter" in classes:
            self.after_filter = True
        if "outcome-tile" in classes:
            self._tile = next((c[len("status-"):].replace("-", " ") for c in classes if c.startswith("status-")), None)
        if "outcome-many" in classes and self._tile:
            self._in_many = True
        if self._in_title and tag == "div":  # a minified build may leave out the title's </p>
            self._in_title = False
        if attrs.get("id") == "outcome-board-title":
            self._in_title = True
            self.title = ""
        if tag in LISTS:
            self.stack.append({"tag": tag})
        elif tag == "li":
            if self.stack and self.stack[-1]["tag"] == "li":
                self._pop()
            self.stack.append({"tag": "li", "text": []})
        elif tag == "details" and "spoiler" in classes:
            # An entry: a spoiler straight inside an item of a <ul> that is not itself inside an item (site.js
            # looks at .list-filter ~ ul > li).
            depth = [f["tag"] for f in self.stack]
            entry = self.after_filter and depth == ["ul", "li"]
            self.stack.append({"tag": "details", "entry": entry, "status": None})

    def handle_endtag(self, tag):
        if tag in LISTS or tag in ("li", "details"):
            self._close(tag)
        if tag == "span":
            self._in_many = False
        if self._in_title and tag in ("h2", "p"):
            self._in_title = False

    def handle_data(self, data):
        for frame in self.stack:
            if frame["tag"] == "li":
                frame["text"].append(data)
        if self._in_many:
            self.tiles[self._tile] = self.tiles.get(self._tile, "") + data
        if self._in_title:
            self.title += data


def check(site):
    path = os.path.join(site.public_dir, REVERSALS_PAGE)
    if not os.path.exists(path):
        return ["%s (page not found)" % REVERSALS_PAGE]
    scan = _Scan()
    with open(path, encoding="utf-8") as handle:
        scan.feed(handle.read())
    scan.close()
    while scan.stack:
        scan._pop()
    counted = {word: many for word, many in scan.counted.items() if many}
    total = sum(counted.values())
    if not total:
        return ["%s (no effects with a spoiler after the list filter)" % REVERSALS_PAGE]
    shown = {word: int(many.strip()) for word, many in scan.tiles.items() if many.strip().isdigit()}
    failures = []
    if shown != counted:
        failures.append("%s (static tiles %s, listed effects %s)" % (REVERSALS_PAGE, shown, counted))
    found = re.search(r"\d+", scan.title or "")
    if not found or int(found.group()) != total:
        failures.append("%s (board title %r, %d effects listed)" % (REVERSALS_PAGE, scan.title, total))
    return failures

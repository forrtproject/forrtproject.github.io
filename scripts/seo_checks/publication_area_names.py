"""/publications/ files each work under one of FORRT's four areas, shown by name in its colour (#1196).

The focus_area values in data/publications.yaml are the area names themselves (content/publications/README).
The research-area filter buttons and the cards' area tags take the FORRT area colours (DESIGN.md §6), set by
their data-area attribute. Reports:
- a card whose category (data-focus) is not one of the four area names, so it would have no colour and no filter;
- a coloured card, tag or filter button that does not show, or filter on, the name of the area whose colour it wears.
A card without a category (data-focus="uncategorized") is allowed: the README recommends a focus_area but does not
require one.
"""

import os
from html.parser import HTMLParser

AREA_NAMES = {
    "edu": "Education & Pedagogy",
    "res": "Metascience & Research",
    "jus": "Social Justice & DEIA",
    "com": "Community & Sustainability",
}
NO_CATEGORY = "uncategorized"
PAGE = os.path.join("publications", "index.html")


class _AreaLabels(HTMLParser):
    """Collects a dict per filter button with data-area and per card (with its area tag's text).
    Parses attributes, so it reads the minified build (unquoted values) as well."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.found = []
        self._card = None
        self._open = None  # the dict whose "text" is being read

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        classes = (attrs.get("class") or "").split()
        if "pub-card" in classes:
            self._card = {"kind": "card", "area": attrs.get("data-area"), "value": attrs.get("data-focus"),
                          "text": None}
            self.found.append(self._card)
        elif tag == "button" and attrs.get("data-area"):
            self._open = {"kind": "filter", "area": attrs["data-area"], "value": attrs.get("data-value"), "text": ""}
            self.found.append(self._open)
        elif "pub-pill-area" in classes and self._card is not None:
            self._open = self._card
            self._open["text"] = ""

    def handle_endtag(self, tag):
        if tag in ("button", "span"):
            self._open = None

    def handle_data(self, data):
        if self._open is not None:
            self._open["text"] += data


def mismatches(text):
    parser = _AreaLabels()
    parser.feed(text)
    parser.close()
    found = []
    names = set(AREA_NAMES.values())
    for item in parser.found:
        kind, area, value = item["kind"], item["area"], item["value"]
        label = (item["text"] or "").strip()
        if kind == "card" and value == NO_CATEGORY and not area and not label:
            continue
        if kind == "card" and value not in names:
            found.append("card with category %s, not one of the four areas" % (value or "(none)"))
            continue
        name = AREA_NAMES.get(area)
        if name is None:
            found.append("%s %s: no FORRT area of that colour" % (kind, area or "(no colour)"))
        elif label != name or value != name:
            found.append("%s %s: %s (filters on %s)" % (kind, area, label or "(no tag)", value or "(nothing)"))
    return found


def check(site):
    path = os.path.join(site.public_dir, PAGE)
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as handle:
        return ["%s (%s)" % (PAGE, m) for m in mismatches(handle.read())]

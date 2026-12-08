"""On /publications/, everything in an area's colour carries that area's name (issue #1196).

The research-area filter buttons and the cards' area tags take the FORRT area colours
(DESIGN.md §6), set by their data-area attribute. Each must show the name of the area
whose colour it wears, so colour and name agree. Reports the button or tag text that
does not match.
"""

import os
from html.parser import HTMLParser

AREA_NAMES = {
    "edu": "Education & Pedagogy",
    "res": "Metascience & Research",
    "jus": "Social Justice & DEIA",
    "com": "Community & Sustainability",
}
PAGE = os.path.join("publications", "index.html")


class _AreaLabels(HTMLParser):
    """Collects (kind, area, text) for each filter button with data-area and for each card's area tag.
    Parses attributes, so it reads the minified build (unquoted values) as well."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.found = []
        self._card_area = None
        self._open = None  # [kind, area, text] being read

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        classes = (attrs.get("class") or "").split()
        if "pub-card" in classes:
            self._card_area = attrs.get("data-area")
            if self._card_area:
                self.found.append(["card", self._card_area, None])
        elif tag == "button" and attrs.get("data-area"):
            self._open = ["filter", attrs["data-area"], ""]
            self.found.append(self._open)
        elif "pub-pill-area" in classes and self._card_area:
            self._open = self.found[-1]
            self._open[2] = ""

    def handle_endtag(self, tag):
        if tag in ("button", "span"):
            self._open = None

    def handle_data(self, data):
        if self._open is not None:
            self._open[2] += data


def mismatches(text):
    parser = _AreaLabels()
    parser.feed(text)
    parser.close()
    found = []
    for kind, area, label in parser.found:
        label = (label or "").strip()
        if label != AREA_NAMES.get(area):
            found.append("%s %s: %s" % (kind, area, label or "(no tag)"))
    return found


def check(site):
    path = os.path.join(site.public_dir, PAGE)
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as handle:
        return ["%s (%s)" % (PAGE, m) for m in mismatches(handle.read())]

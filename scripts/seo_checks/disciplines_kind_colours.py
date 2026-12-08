"""The Disciplines page colours its resource kinds without the area colours (issue #1196).

DESIGN.md §6 keeps --edu, --res, --jus and --com for FORRT's four areas. On
/disciplines/ the key's swatches, the bars of kinds and the resources' labels colour
kinds of resource (disciplines/colors.html), so none of them may use an area colour.
Reports each kind colour that does.
"""

import os
import re
from html.parser import HTMLParser

PAGE = os.path.join("disciplines", "index.html")
AREA = re.compile(r"var\(--(edu|res|jus|com)\)")


class _KindColours(HTMLParser):
    """Collects the kind colours: the --k of swatches and bar segments, and the labels' backgrounds.
    Parses attributes, so it reads the minified build (unquoted values) as well."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.colours = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        style = attrs.get("style") or ""
        classes = (attrs.get("class") or "").split()
        for decl in style.split(";"):
            name, _, value = decl.partition(":")
            name = name.strip()
            if name == "--k" or (name == "background" and "disciplines-category-badge" in classes):
                self.colours.append(value.strip())


def area_colours(text):
    parser = _KindColours()
    parser.feed(text)
    parser.close()
    return sorted({c for c in parser.colours if AREA.search(c)})


def check(site):
    path = os.path.join(site.public_dir, PAGE)
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as handle:
        return ["%s (%s)" % (PAGE, c) for c in area_colours(handle.read())]

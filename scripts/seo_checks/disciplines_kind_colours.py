"""The Disciplines page colours its resource kinds without the area colours (issue #1196).

DESIGN.md §6 keeps --edu, --res, --jus and --com for FORRT's four areas. On
/disciplines/ the key's swatches, the bars of kinds and the resources' labels colour
kinds of resource (disciplines/colors.html), so none of them may use an area colour.
Reports each kind colour that does. A custom property such as var(--kind-data) is
resolved through the built stylesheets, so a token defined as an area colour, by name or
by value, fails too.
"""

import os
import re
from html.parser import HTMLParser

PAGE = os.path.join("disciplines", "index.html")
AREA = re.compile(r"var\(--(edu|res|jus|com)\)")
DEFINITION = re.compile(r"(--[\w-]+)\s*:\s*([^;}]+)")
VAR = re.compile(r"var\((--[\w-]+)\)")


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


def css_definitions(public_dir):
    """Each custom property defined in the built stylesheets (css/*.css), with its value."""
    found = {}
    folder = os.path.join(public_dir, "css")
    for name in sorted(os.listdir(folder)) if os.path.isdir(folder) else []:
        if name.endswith(".css"):
            with open(os.path.join(folder, name), encoding="utf-8") as handle:
                for prop, value in DEFINITION.findall(handle.read()):
                    found.setdefault(prop, value.strip())
    return found


def resolve(colour, definitions, depth=5):
    """The colour with each var(--x) that is not an area colour replaced by its definition."""
    for _ in range(depth):
        if AREA.search(colour):
            break
        expanded = VAR.sub(lambda m: definitions.get(m.group(1), m.group(0)), colour)
        if expanded == colour:
            break
        colour = expanded
    return colour


def area_colours(text, definitions=None):
    parser = _KindColours()
    parser.feed(text)
    parser.close()
    definitions = definitions or {}
    area_values = {definitions[a].lower() for a in ("--edu", "--res", "--jus", "--com") if a in definitions}

    def is_area(colour):
        resolved = resolve(colour, definitions)
        return bool(AREA.search(resolved)) or resolved.strip().lower() in area_values

    return sorted({c for c in parser.colours if is_area(c)})


def check(site):
    path = os.path.join(site.public_dir, PAGE)
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as handle:
        text = handle.read()
    return ["%s (%s)" % (PAGE, c) for c in area_colours(text, css_definitions(site.public_dir))]

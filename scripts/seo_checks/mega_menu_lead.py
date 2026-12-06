"""Mega-menu overview links sit in .mega-top above .mega-inner, and RepHub lists its tools.

Every top-level mega menu (.mega) with an overview link (.mega-lead) must place it inside
.mega-top rather than inside a column in .mega-inner. The Replication Hub menu must also
include FLoRA Explorer, R2 Mentorship Program, and Replication Journal Federation.
"""

from html.parser import HTMLParser
from pathlib import Path

REQUIRED_REPHUB_SUFFIXES = (
    "/flora-explorer/",
    "https://ejournals.uni-muenster.de/replicationresearch/mentorshipprogram",
    "/rjf/",
)


class _MegaParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.menus = {}  # id -> {"top_leads": [], "inner_leads": [], "hrefs": set()}
        self._menu_id = None
        self._menu_depth = 0
        self._in_top = 0
        self._in_inner = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        classes = set((attrs.get("class") or "").split())
        if tag == "div":
            if self._menu_id is not None:
                self._menu_depth += 1
                if self._in_top:
                    self._in_top += 1
                elif "mega-top" in classes:
                    self._in_top = 1
                if self._in_inner:
                    self._in_inner += 1
                elif "mega-inner" in classes:
                    self._in_inner = 1
            elif "mega" in classes and attrs.get("id"):
                self._menu_id = attrs["id"]
                self._menu_depth = 1
                self.menus[self._menu_id] = {"top_leads": [], "inner_leads": [], "hrefs": set()}
        elif tag == "a" and self._menu_id is not None:
            href = attrs.get("href") or ""
            menu = self.menus[self._menu_id]
            if href:
                menu["hrefs"].add(href)
            if "mega-lead" in classes:
                if self._in_top:
                    menu["top_leads"].append(href)
                elif self._in_inner:
                    menu["inner_leads"].append(href)

    def handle_endtag(self, tag):
        if tag != "div" or self._menu_id is None:
            return
        if self._in_top:
            self._in_top -= 1
        if self._in_inner:
            self._in_inner -= 1
        self._menu_depth -= 1
        if self._menu_depth == 0:
            self._menu_id = None


def check(site):
    index = Path(site.public_dir) / "index.html"
    if not index.is_file():
        return []
    parser = _MegaParser()
    parser.feed(index.read_text(encoding="utf-8", errors="replace"))
    if not parser.menus:
        return []
    failures = []
    for menu_id, info in sorted(parser.menus.items()):
        if info["inner_leads"]:
            failures.append(f"{menu_id}: .mega-lead inside .mega-inner ({', '.join(info['inner_leads'])})")
        if not info["top_leads"]:
            failures.append(f"{menu_id}: missing .mega-lead in .mega-top")
    rephub = parser.menus.get("menu-replications")
    if rephub is not None:
        for suffix in REQUIRED_REPHUB_SUFFIXES:
            if not any(href.endswith(suffix) for href in rephub["hrefs"]):
                failures.append(f"menu-replications: missing link ending in {suffix}")
    return failures

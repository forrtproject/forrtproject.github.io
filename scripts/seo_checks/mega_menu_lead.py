"""Mega-menu overview links sit in .mega-top before .mega-inner, and RepHub lists its tools.

Every top-level mega menu (.mega) must place its .mega-lead overview link inside .mega-top
before .mega-inner rather than inside a column in .mega-inner. The Replication Hub menu
(menu-replications) must be present and link to FLoRA Explorer, R2 Mentorship Program, and
Replication Journal Federation on their expected hosts/paths.
"""

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

REQUIRED_REPHUB_FORRT_PATHS = (
    "/flora-explorer/",
    "/rjf/",
)
REQUIRED_REPHUB_EXTERNAL_URLS = (
    "https://ejournals.uni-muenster.de/replicationresearch/mentorshipprogram",
)
FORRT_HOSTS = {"forrt.org", "www.forrt.org"}


def _matches_forrt_path(href, required_path):
    """True when href points to required_path on forrt.org or as a site-relative path."""
    if not href or href.startswith("//"):
        return False
    parsed = urlparse(href)
    if parsed.scheme or parsed.netloc:
        if parsed.scheme != "https" or parsed.netloc.lower() not in FORRT_HOSTS:
            return False
        path = parsed.path
    else:
        if not parsed.path.startswith("/"):
            return False
        path = parsed.path
    return path == required_path or path.endswith(required_path)


class _MegaParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        # id -> {"top_leads": [], "inner_leads": [], "hrefs": set(), "saw_inner": bool, "top_after_inner": bool}
        self.menus = {}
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
                menu = self.menus[self._menu_id]
                if self._in_top:
                    self._in_top += 1
                elif "mega-top" in classes:
                    self._in_top = 1
                    if menu["saw_inner"]:
                        menu["top_after_inner"] = True
                if self._in_inner:
                    self._in_inner += 1
                elif "mega-inner" in classes:
                    self._in_inner = 1
                    menu["saw_inner"] = True
            elif "mega" in classes and attrs.get("id"):
                self._menu_id = attrs["id"]
                self._menu_depth = 1
                self.menus[self._menu_id] = {
                    "top_leads": [],
                    "inner_leads": [],
                    "hrefs": set(),
                    "saw_inner": False,
                    "top_after_inner": False,
                }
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
        return ["index.html: no .mega menus found"]
    failures = []
    for menu_id, info in sorted(parser.menus.items()):
        if info["inner_leads"]:
            failures.append(f"{menu_id}: .mega-lead inside .mega-inner ({', '.join(info['inner_leads'])})")
        if not info["top_leads"]:
            failures.append(f"{menu_id}: missing .mega-lead in .mega-top")
        if info["top_after_inner"]:
            failures.append(f"{menu_id}: .mega-top appears after .mega-inner")
    rephub = parser.menus.get("menu-replications")
    if rephub is None:
        failures.append("index.html: missing menu-replications")
    else:
        for req_path in REQUIRED_REPHUB_FORRT_PATHS:
            if not any(_matches_forrt_path(href, req_path) for href in rephub["hrefs"]):
                failures.append(f"menu-replications: missing FORRT link for {req_path}")
        for req_url in REQUIRED_REPHUB_EXTERNAL_URLS:
            if req_url not in rephub["hrefs"]:
                failures.append(f"menu-replications: missing {req_url}")
    return failures

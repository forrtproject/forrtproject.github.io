"""Menus and the glossary term list mark the current page, and only it (#1384).

The header's main menu, the footer's menu columns and a glossary term's list of terms are rendered once and
shared between pages (partialCached), then told which page they sit on: the menus through
functions/menu_cache_key.html, the term list by marking its link in glossary_terms.html. Reports a page where one
of them marks a link to another page with aria-current="page", or leaves its own link unmarked, as a wrong cache
key or a missed match would. Links are compared by path, as for a site built at the domain root (deploy.yaml).
"""

import os
import re
from html.parser import HTMLParser
from urllib.parse import unquote, urlparse

# Quotes optional: deploy.yaml builds with --minify, which drops them from attribute values.
REGIONS = (
    (re.compile(r"""<nav\b[^>]*\bid=["']?primaryNav\b"""), "</nav>"),
    (re.compile(r"""<footer\b[^>]*\bclass=["']?site-foot\b"""), "</footer>"),
    (re.compile(r"""<nav\b[^>]*\bclass=["']?term-list\b"""), "</nav>"),
)


PAGER = re.compile(r"/page/\d+$")


def _path(href):
    """The link's path, or None when it can never be the current page, as menu_link.html compares whole URLs:
    other sites, mailto:, and links to a section ("#calendar") or with a query."""
    parsed = urlparse(href or "")
    if parsed.scheme or parsed.netloc or parsed.fragment or parsed.query or not parsed.path:
        return None
    return unquote(parsed.path).rstrip("/")


class _Links(HTMLParser):
    """Collects (path, marked) for each link in a region. In the footer, only the menu columns count: the <div>s
    headed by an <h2>, not the brand, newsletter or legal links."""

    def __init__(self, footer):
        super().__init__(convert_charrefs=True)
        self.links = []
        self._footer = footer
        self._divs = 0
        self._column = None  # depth of the open menu column, in the footer

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "div":
            self._divs += 1
        elif tag == "h2" and self._footer and self._column is None:
            self._column = self._divs
        elif tag == "a" and (not self._footer or self._column is not None):
            if "href" in attrs:
                self.links.append((_path(attrs["href"]), attrs.get("aria-current") == "page"))

    def handle_endtag(self, tag):
        if tag == "div":
            if self._column == self._divs:
                self._column = None
            self._divs -= 1


def mismatches(html, own):
    """Links in the menus and term list whose aria-current disagrees with whether they point at `own`. A page of a
    paginated list counts as the list: Hugo gives it the list's RelPermalink, which menu_link compares."""
    own = PAGER.sub("", unquote(own).rstrip("/"))
    found = []
    for start_re, end in REGIONS:
        match = start_re.search(html)
        if not match:
            continue
        stop = html.find(end, match.end())
        parser = _Links(footer=end == "</footer>")
        parser.feed(html[match.start():stop if stop >= 0 else len(html)])
        found += [(path, marked) for path, marked in parser.links if (path == own) != marked]
    return found


def check(site):
    failures = []
    for page in site.pages:
        with open(os.path.join(site.public_dir, page.path), encoding="utf-8", errors="replace") as handle:
            if mismatches(handle.read(), page.url_path):
                failures.append(page.path)
    return failures

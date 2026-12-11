"""The parsed build that every check in this folder receives.

`load_site(public_dir)` reads each index.html under the build once. A check's
`check(site)` uses `site.pages` (one `Page` per index.html, sorted by path),
`site.home` (the homepage's `Page`, or None) and `site.public_dir`.
"""

import os
from html.parser import HTMLParser
from urllib.parse import unquote, urlparse


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.h1_texts = []
        self._h1_depth = 0
        self._h1_buffer = []
        self.imgs = []
        self.meta = {}
        self.metas = []
        self.jsonld = []
        self._jsonld_buffer = None
        self.canonical = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "h1":
            self._h1_depth += 1
        elif tag == "img":
            self.imgs.append(attrs)
        elif tag == "meta":
            self.metas.append(attrs)
            key = attrs.get("property") or attrs.get("name")
            if key and key not in self.meta:
                self.meta[key] = attrs.get("content") or ""
        elif tag == "script" and attrs.get("type") == "application/ld+json":
            self._jsonld_buffer = []
        elif tag == "link" and attrs.get("rel") == "canonical":
            self.canonical = attrs.get("href")

    def handle_endtag(self, tag):
        if tag == "script" and self._jsonld_buffer is not None:
            self.jsonld.append("".join(self._jsonld_buffer))
            self._jsonld_buffer = None
        elif tag == "h1" and self._h1_depth > 0:
            self._h1_depth -= 1
            if self._h1_depth == 0:
                self.h1_texts.append("".join(self._h1_buffer).strip())
                self._h1_buffer = []

    def handle_data(self, data):
        if self._jsonld_buffer is not None:
            self._jsonld_buffer.append(data)
        if self._h1_depth > 0:
            self._h1_buffer.append(data)


class Page:
    def __init__(self, path, parser):
        self.path = path
        self.h1_texts = parser.h1_texts
        self.imgs = parser.imgs
        self.meta = parser.meta
        self.descriptions = [m.get("content") or "" for m in parser.metas
                             if (m.get("name") or "").lower() == "description"]
        robots = " ".join((m.get("content") or "").lower() for m in parser.metas
                          if (m.get("name") or "").lower() == "robots")
        self.refreshes = [m.get("content") or "" for m in parser.metas
                          if (m.get("http-equiv") or "").lower() == "refresh"]
        url_path = "/" + os.path.dirname(path).replace(os.sep, "/")
        self.url_path = url_path.rstrip("/") + "/"
        elsewhere = (parser.canonical is not None and
                     unquote(urlparse(parser.canonical).path) != unquote(self.url_path))
        # Redirect stubs, noindexed pages and pages canonicalised to another URL
        # never reach search results as such.
        self.noindex = "noindex" in robots
        self.indexable = not self.noindex and not self.refreshes and not elsewhere
        self.jsonld = parser.jsonld
        self.canonical = parser.canonical

    @property
    def imgs_without_alt(self):
        return [img for img in self.imgs if "alt" not in img]

    @property
    def imgs_without_dims(self):
        return [img for img in self.imgs
                if "width" not in img or "height" not in img]


def load_pages(public_dir):
    pages = []
    for root, _dirs, files in os.walk(public_dir):
        for name in files:
            if name != "index.html":
                continue
            full = os.path.join(root, name)
            parser = PageParser()
            with open(full, encoding="utf-8", errors="replace") as handle:
                parser.feed(handle.read())
            parser.close()
            pages.append(Page(os.path.relpath(full, public_dir), parser))
    pages.sort(key=lambda page: page.path)
    return pages


class Site:
    def __init__(self, public_dir, pages):
        self.public_dir = public_dir
        self.pages = pages
        self.home = next((p for p in pages if p.path == "index.html"), None)


def load_site(public_dir):
    return Site(public_dir, load_pages(public_dir))


def page_from_html(text, path="index.html"):
    """One parsed page, for tests."""
    parser = PageParser()
    parser.feed(text)
    parser.close()
    return Page(path, parser)


SHARE_IMAGE_EXTS = (".png", ".jpg", ".jpeg")


def is_share_format(url):
    """X and LinkedIn show previews for PNG and JPEG share images, not WebP (#870)."""
    return url.split("?")[0].lower().endswith(SHARE_IMAGE_EXTS)

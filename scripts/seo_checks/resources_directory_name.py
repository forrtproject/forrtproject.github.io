"""The resources directory goes by one name, for learning as well as teaching.

The menu said "Curated Resources", the directory's heading and every
resource's breadcrumb "Teaching resources", and the browser tab "Resources".
The directory's <title>, share title, <h1> and breadcrumb, and the link back to
it from each resource page's breadcrumb, now give the same name.

The collection holds learning resources too, so neither the directory's lede
nor the home page's topics heading calls it a collection for teaching alone
(they said "for teaching" and "Teaching resources by topic").
"""

import glob
import html
import os
import re

# Quotes optional: deploy.yaml builds with --minify, which drops them from attribute
# values that need none (class=crumbs, href=/resources/). The og:title content keeps
# its quotes, because " | FORRT" always gives it a space.
TITLE = re.compile(r"<title>(.*?)</title>", re.S)
OG_TITLE = re.compile(r'<meta property="?og:title"? content="([^"]*)"')
H1 = re.compile(r"<h1[^>]*>(.*?)</h1>", re.S)
CRUMBS = re.compile(r'<nav class="?crumbs(?=[\s">])"?[^>]*>(.*?)</nav>', re.S)
CURRENT = re.compile(r'aria-current="?page"?>(.*?)</span>', re.S)
BACK = re.compile(r'<a href="?[^"\s>]*/resources/?"?>(.*?)</a>', re.S)
SUFFIX = re.compile(r"\s+\|\s+FORRT$")
LEDE = re.compile(r'<p class="?lede"?>(.*?)</p>', re.S)
TOPICS = re.compile(r'<h2 id="?topics-h"?>(.*?)</h2>', re.S)


def _text(pattern, page):
    match = pattern.search(page)
    return SUFFIX.sub("", html.unescape(re.sub(r"<[^>]+>", "", match.group(1))).strip()) if match else None


def _read(path):
    with open(path, encoding="utf-8", errors="replace") as handle:
        return handle.read()


def _crumbs(page):
    match = CRUMBS.search(page)
    return match.group(1) if match else ""


def _teaching_only(text):
    """True when text describes the collection as for teaching but not learning."""
    words = text.lower()
    return "teaching" in words and "learning" not in words


def check(site):
    directory = os.path.join(site.public_dir, "resources", "index.html")
    if not os.path.exists(directory):
        return []  # Small fixtures have no directory.
    page = _read(directory)
    name = _text(H1, page)
    names = {name, _text(TITLE, page), _text(OG_TITLE, page), _text(CURRENT, _crumbs(page))}
    lede = _text(LEDE, page)
    failures = []
    if None in names or len(names) != 1 or lede is None or _teaching_only(lede):
        failures.append("resources/index.html")
    home = os.path.join(site.public_dir, "index.html")
    topics = _text(TOPICS, _read(home)) if os.path.exists(home) else None
    if topics is None or _teaching_only(topics):
        failures.append("index.html")
    for path in sorted(glob.glob(os.path.join(site.public_dir, "curated_resources", "*", "index.html"))):
        back = _text(BACK, _crumbs(_read(path)))
        if back != name:
            failures.append(os.path.relpath(path, site.public_dir))
    return failures

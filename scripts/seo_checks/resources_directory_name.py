"""The resources directory goes by one name.

The menu said "Curated Resources", the directory's heading and every
resource's breadcrumb "Teaching resources", and the browser tab "Resources".
The directory's <title>, share title, <h1> and breadcrumb, and the link back to
it from each resource page's breadcrumb, now give the same name.
"""

import glob
import html
import os
import re

TITLE = re.compile(r"<title>(.*?)</title>", re.S)
OG_TITLE = re.compile(r'<meta property="og:title" content="([^"]*)"')
H1 = re.compile(r"<h1[^>]*>(.*?)</h1>", re.S)
CRUMBS = re.compile(r'<nav class="crumbs"[^>]*>(.*?)</nav>', re.S)
CURRENT = re.compile(r'aria-current="page">(.*?)</span>', re.S)
BACK = re.compile(r'<a href="[^"]*/resources/?">(.*?)</a>', re.S)
SUFFIX = re.compile(r"\s+\|\s+FORRT$")


def _text(pattern, page):
    match = pattern.search(page)
    return SUFFIX.sub("", html.unescape(re.sub(r"<[^>]+>", "", match.group(1))).strip()) if match else None


def _read(path):
    with open(path, encoding="utf-8", errors="replace") as handle:
        return handle.read()


def _crumbs(page):
    match = CRUMBS.search(page)
    return match.group(1) if match else ""


def check(site):
    directory = os.path.join(site.public_dir, "resources", "index.html")
    if not os.path.exists(directory):
        return []  # Small fixtures have no directory.
    page = _read(directory)
    name = _text(H1, page)
    names = {name, _text(TITLE, page), _text(OG_TITLE, page), _text(CURRENT, _crumbs(page))}
    failures = [] if None not in names and len(names) == 1 else ["resources/index.html"]
    for path in sorted(glob.glob(os.path.join(site.public_dir, "curated_resources", "*", "index.html"))):
        back = _text(BACK, _crumbs(_read(path)))
        if back is not None and back != name:
            failures.append(os.path.relpath(path, site.public_dir))
    return failures

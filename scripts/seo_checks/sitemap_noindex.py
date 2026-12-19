"""No noindexed page is listed in the sitemap.

No URL in sitemap.xml (or the sitemaps a sitemap index lists) is a page with
robots noindex, which sends search engines contradictory signals. A missing
sitemap, or one that lists no URLs, fails.
"""

import os
from urllib.parse import unquote, urlparse
from xml.etree import ElementTree

SITEMAP_NS = "http://www.sitemaps.org/schemas/sitemap/0.9"


def sitemap_paths(public_dir, name="sitemap.xml"):
    """URL paths listed in a sitemap, following a sitemap index into its sitemaps (read
    from public_dir by URL path, as Hugo writes them alongside the pages). Raises
    FileNotFoundError for a missing sitemap, so a check never passes on no URLs."""
    root = ElementTree.parse(os.path.join(public_dir, name)).getroot()
    locs = [unquote(urlparse(loc.text.strip()).path)
            for loc in root.iter("{%s}loc" % SITEMAP_NS) if loc.text]
    if root.tag == "{%s}sitemapindex" % SITEMAP_NS:
        return [p for loc in locs for p in sitemap_paths(public_dir, loc.lstrip("/"))]
    return locs


def check(site):
    public_dir = site.public_dir
    try:
        listed = sitemap_paths(public_dir)
    except FileNotFoundError as missing:
        return ["%s (not found)" % os.path.relpath(missing.filename, public_dir)]
    if not listed:
        return ["sitemap.xml (lists no URLs)"]
    noindexed = {p.url_path for p in site.pages if p.noindex}
    return [p for p in listed if p in noindexed]

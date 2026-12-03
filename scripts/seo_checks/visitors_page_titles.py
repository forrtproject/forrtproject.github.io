"""The Visitors page names its most-read pages by title.

It shows no path for a page this build has: its lookup once failed for every page
and showed "forrt.org/tags/" instead. A bare path is right only for a page this
build does not have.
"""

import os
import re
from urllib.parse import unquote, urlparse

VISITORS_PAGE_LINK = re.compile(r'<a href="?([^" >]+)"?[^>]*>([^<]*)</a>')


def check(site):
    public_dir = site.public_dir
    path = os.path.join(public_dir, "about", "visitors", "index.html")
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8", errors="replace") as handle:
        html = handle.read()
    lists = re.findall(r'(?s)<ol class="?vis-ranked vis-pages"?>(.*?)</ol>', html)
    if not lists:
        if "No page views reported for this period yet." in html:
            return []
        return ["about/visitors/index.html: no list of most-read pages (ol.vis-pages)"]
    # A preview build serves the site under a prefix (e.g. /rebrand-doors/).
    prefix = urlparse(site.home.canonical).path.rstrip("/") if site.home and site.home.canonical else ""
    failures = []
    for href, text in (link for block in lists for link in VISITORS_PAGE_LINK.findall(block)):
        text = text.strip()
        href_path = unquote(urlparse(href).path)
        if prefix and (href_path == prefix or href_path.startswith(prefix + "/")):
            href_path = href_path[len(prefix):]
        rel = href_path.strip("/")
        target = os.path.join(public_dir, rel, "index.html") if rel else os.path.join(public_dir, "index.html")
        if re.match(r"(?:https?://)?(?:www\.)?forrt\.org|/", text) and os.path.exists(target):
            # Analytics still lists a renamed page's old address, which is now a redirect without a title.
            with open(target, encoding="utf-8", errors="replace") as handle:
                if re.search(r"http-equiv=[\"']?refresh", handle.read(2000)):
                    continue
            failures.append("about/visitors/index.html: %s is shown as %r, not its title" % (href, text))
    return sorted(set(failures))

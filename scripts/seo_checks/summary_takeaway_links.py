"""Summary takeaways link directly to their destinations (#1256).

Summary takeaway links have a destination and bypass Google's redirect.
"""

import re


def check(site):
    redirect = re.compile(r"^https?://www\.google\.com/url(?:[?#]|$)", re.I)
    return [f"{page.path}: {href!r}" for page in site.pages for href in page.takeaway_links
            if href in ("", "#", "#ZgotmplZ") or redirect.match(href)]

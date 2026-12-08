"""The clusters' sidebar gives no sub-cluster reference counts (#1196).

A fixed count in the sidebar ("27") disagreed with the sub-cluster's own row,
which leaves out specialist resources and follows the filters ("25 references
(2 specialist hidden)"). The sidebar's badge holds only the teaching-materials dot.
"""

import os
import re

# A sidebar badge whose text, after any dot, starts with a number.
COUNTED_BADGE = re.compile(r'<span class="badge badge-pill">(?:<span class="lp-dot"[^>]*></span>)?\s*\d')


def check(site):
    clusters_dir = os.path.join(site.public_dir, "clusters")
    found = []
    for root, _dirs, files in os.walk(clusters_dir):
        if "index.html" in files:
            full = os.path.join(root, "index.html")
            with open(full, encoding="utf-8", errors="replace") as handle:
                if COUNTED_BADGE.search(handle.read()):
                    found.append(os.path.relpath(full, site.public_dir))
    return sorted(found)

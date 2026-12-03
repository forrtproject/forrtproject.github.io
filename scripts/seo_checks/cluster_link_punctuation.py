"""Cluster links carry no trailing sentence punctuation (#845).

External links on cluster pages do not swallow the punctuation after them.
"""

import os
import re

CLUSTER_EXTERNAL_HREF = re.compile(r'<a\b[^>]*\bhref="(https?://[^"]+)"', re.I)


def has_trailing_sentence_punctuation(href):
    """True when an external href ends with trailing prose punctuation or an unmatched closer."""
    if not href:
        return False
    if href[-1] in ".,;:!?":
        return True
    if href.endswith(")") and href.count(")") > href.count("("):
        return True
    if href.endswith("]") and href.count("]") > href.count("["):
        return True
    return False


def check(site):
    public_dir = site.public_dir
    clusters_dir = os.path.join(public_dir, "clusters")
    if not os.path.isdir(clusters_dir):
        return []
    failures = []
    for root, _, names in os.walk(clusters_dir):
        for name in sorted(names):
            if name != "index.html":
                continue
            full_path = os.path.join(root, name)
            rel = os.path.relpath(full_path, public_dir).replace(os.sep, "/")
            with open(full_path, encoding="utf-8", errors="replace") as handle:
                text = handle.read()
            bad = sorted({
                href for href in CLUSTER_EXTERNAL_HREF.findall(text)
                if has_trailing_sentence_punctuation(href)
            })
            if bad:
                failures.append("%s (%s)" % (rel, ", ".join(bad[:3])))
    return sorted(failures)

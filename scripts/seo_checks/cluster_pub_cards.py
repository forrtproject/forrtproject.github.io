"""Cluster references with a publication card render as cards, whatever their DOI's case (#1370).

data/pub_cards.json is keyed by lower-case DOI, while the clusters data keeps each
DOI's own case (10.7554/eLife.16800). A reference whose DOI is a card key in any
case must not render as a plain reference, and cards and their buttons must carry
the key itself in data-doi, which featured-resources.js looks up.
"""

import json
import os
from html.parser import HTMLParser

CARDS = os.path.join(os.path.dirname(__file__), "..", "..", "data", "pub_cards.json")


class _DoiParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.dois = []  # (is plain reference, data-doi)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("data-doi"):
            plain = "publication-item" in (attrs.get("class") or "").split()
            self.dois.append((plain, attrs["data-doi"]))


def check(site, cards_path=CARDS):
    if not os.path.exists(cards_path):
        return []
    with open(cards_path, encoding="utf-8") as handle:
        keys = set(json.load(handle) or {})
    failures = []
    clusters_dir = os.path.join(site.public_dir, "clusters")
    for root, _dirs, files in os.walk(clusters_dir):
        if "index.html" not in files:
            continue
        full = os.path.join(root, "index.html")
        parser = _DoiParser()
        with open(full, encoding="utf-8", errors="replace") as handle:
            parser.feed(handle.read())
        rel = os.path.relpath(full, site.public_dir)
        for plain, doi in sorted(set(parser.dois)):
            if plain and doi.lower() in keys:
                failures.append("%s: %s shows as a plain reference" % (rel, doi))
            elif not plain and doi not in keys and doi.lower() in keys:
                failures.append("%s: data-doi %s is not the card key" % (rel, doi))
    return sorted(failures)

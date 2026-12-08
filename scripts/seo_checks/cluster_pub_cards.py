"""Cluster references with a publication card render as cards, whatever their DOI's case.

The publication cards (data/pub_cards.json, published as the file that
FORRT_PUB_CARDS_URL names) are keyed by lower-case DOI, while the clusters data
keeps each DOI's own case, such as 10.7554/eLife.16800 (#1370). On the cluster
pages, a reference whose DOI is a card key in any case must render as a card,
not as a plain reference, and every card and card control (reference, Save,
vote) must carry the key itself in data-doi, which featured-resources.js looks
up. Fails too if no cluster page, no cards file or no reference with a DOI is
found.
"""

import json
import os
import re
from html.parser import HTMLParser

CARDS_URL = re.compile(r'FORRT_PUB_CARDS_URL\s*=\s*"([^"]+)"')


class _DoiParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.plain = []      # DOIs of references shown as plain text
        self.keyed = []      # DOIs on cards and their buttons

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        doi = attrs.get("data-doi")
        if not doi:
            return
        classes = (attrs.get("class") or "").split()
        if "publication-item" in classes:
            self.plain.append(doi)
        else:
            self.keyed.append(doi)


def _find_file(public_dir, name):
    for root, _dirs, files in os.walk(public_dir):
        if name in files:
            return os.path.join(root, name)
    return None


def check(site):
    public_dir = site.public_dir
    clusters_dir = os.path.join(public_dir, "clusters")
    pages = []
    for root, _dirs, files in os.walk(clusters_dir):
        if "index.html" in files:
            full = os.path.join(root, "index.html")
            with open(full, encoding="utf-8", errors="replace") as handle:
                pages.append((os.path.relpath(full, public_dir), handle.read()))
    if not pages:
        return ["clusters/ (no cluster pages found)"]

    cards_name = None
    for _path, html in pages:
        match = CARDS_URL.search(html)
        if match:
            cards_name = match.group(1).replace("\\/", "/").rsplit("/", 1)[-1]
            break
    cards_path = _find_file(public_dir, cards_name) if cards_name else None
    if not cards_path:
        return ["clusters/ (no publication cards file found)"]
    with open(cards_path, encoding="utf-8") as handle:
        keys = set(json.load(handle) or {})
    if not keys:
        return ["%s (no publication cards)" % os.path.relpath(cards_path, public_dir)]

    found, references = [], 0
    for path, html in sorted(pages):
        parser = _DoiParser()
        parser.feed(html)
        parser.close()
        references += len(parser.plain) + len(parser.keyed)
        for doi in parser.plain:
            if doi.lower() in keys:
                found.append("%s: %s shows as a plain reference" % (path, doi))
        for doi in sorted(set(parser.keyed)):
            if doi not in keys and doi.lower() in keys:
                found.append("%s: card or button data-doi %s does not use the card key" % (path, doi))
    if not references:
        return ["clusters/ (no references with a DOI found)"]
    return found

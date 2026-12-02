"""The FLoRA page shows its citation.

The FLoRA page (replication-hub/flora/) contains the FLoRA citation with a DOI
link.
"""

import os
import re

FLORA_PAGE = "replication-hub/flora/index.html"
# The dataset citation (static/data/fred_citation.txt, from FReD-data) names FLoRA and links its DOI. The DOI is
# not fixed here: FReD-data moved it from OSF (10.17605/OSF.IO/9R62X) to Zenodo, and a later version will move it again.
FLORA_CITATION = re.compile(
    r"Library of Reproduction and Replication Attempts \(FLoRA\).{0,300}?href=[\"']?https://doi\.org/10\.\d{4,9}/", re.S)


def check(site):
    path = os.path.join(site.public_dir, FLORA_PAGE)
    if not os.path.exists(path):
        return ["%s (page not found)" % FLORA_PAGE]
    with open(path, encoding="utf-8") as handle:
        html = handle.read()
    if not FLORA_CITATION.search(html):
        return ["%s (no FLoRA DOI in the citation)" % FLORA_PAGE]
    return []

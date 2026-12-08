"""Check the cluster descriptions in data/clusters_v4.json.

The cluster pages show each cluster's number of sub-clusters beside its description
(clusters/hero.html and clusters/cluster_section.html), so a description that also
states it repeats the number. Remove such a statement in the Clusters Google Doc,
then regenerate (see scripts/parse_clusters_to_sheet.py).
"""
import json
import re
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "clusters_v4.json"
STATED_COUNT = re.compile(r"(?i)\b\d+\s+sub-?\s?clusters?\b")


class StatedSubClusterCounts(unittest.TestCase):
    def test_descriptions_leave_the_count_to_the_page(self):
        clusters = json.loads(DATA.read_text(encoding="utf-8"))["clusters"]
        for cluster in clusters:
            with self.subTest(cluster=cluster["number"]):
                self.assertIsNone(STATED_COUNT.search(cluster["description"]))


if __name__ == "__main__":
    unittest.main()

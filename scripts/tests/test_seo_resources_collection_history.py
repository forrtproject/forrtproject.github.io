import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seo_checks import resources_collection_history  # noqa: E402
from seo_checks._site import Site  # noqa: E402

HISTORY = '<details class="collection-about collection-history"><summary>How the collection grew</summary></details>'
HEADING = '<section class="collection-note"><h2 id="collection-h">Missing a resource?</h2></section>'


class ResourcesCollectionHistoryCheck(unittest.TestCase):
    def failures(self, body):
        with tempfile.TemporaryDirectory() as public:
            if body is not None:
                page = Path(public) / "resources" / "index.html"
                page.parent.mkdir(parents=True)
                page.write_text(body, encoding="utf-8")
            return resources_collection_history.check(Site(public, []))

    def test_history_before_heading_passes(self):
        self.assertEqual(self.failures(HISTORY + HEADING), [])

    def test_history_under_heading_or_either_missing_fails(self):
        for body in (HEADING + HISTORY, HEADING, HISTORY):
            self.assertEqual(self.failures(body), ["resources/index.html"], body)

    def test_no_directory_passes(self):
        self.assertEqual(self.failures(None), [])


if __name__ == "__main__":
    unittest.main()

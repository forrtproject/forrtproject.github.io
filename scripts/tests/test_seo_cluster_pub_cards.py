import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from seo_checks import cluster_pub_cards  # noqa: E402
from seo_checks._site import Site  # noqa: E402

PAGE = "clusters/cluster-6/index.html"


def failures(body):
    with tempfile.TemporaryDirectory() as public:
        page = Path(public) / PAGE
        page.parent.mkdir(parents=True)
        page.write_text(body, encoding="utf-8")
        cards = Path(public) / "pub_cards.json"
        cards.write_text(json.dumps({"10.7554/elife.16800": {}}), encoding="utf-8")
        return cluster_pub_cards.check(Site(public, []), cards_path=str(cards))


class ClusterPubCardsCheck(unittest.TestCase):
    def test_card_keyed_by_lower_case_doi_passes(self):
        body = ('<div class="fc-card" data-doi="10.7554/elife.16800"><button class="fc-vote-btn" '
                'data-doi="10.7554/elife.16800"></button></div>'
                '<div class="fc-card publication-item" data-doi="10.1000/XYZ"></div>')
        self.assertEqual(failures(body), [])

    def test_plain_reference_with_a_card_fails(self):
        body = '<div class="fc-card publication-item" data-doi="10.7554/eLife.16800"></div>'
        self.assertEqual(failures(body), ["%s: 10.7554/eLife.16800 shows as a plain reference" % PAGE])

    def test_button_with_original_case_fails(self):
        body = ('<div class="fc-card" data-doi="10.7554/elife.16800">'
                '<button class="fr-bookmark-btn" data-doi="10.7554/eLife.16800"></button></div>')
        self.assertEqual(failures(body), ["%s: data-doi 10.7554/eLife.16800 is not the card key" % PAGE])


if __name__ == "__main__":
    unittest.main()

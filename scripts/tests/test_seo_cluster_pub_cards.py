import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from seo_checks import cluster_pub_cards  # noqa: E402
from seo_checks._site import Site  # noqa: E402

CARDS = "/data/pub_cards.abc123.json"
SCRIPT = '<script>window.FORRT_PUB_CARDS_URL = "%s";</script>' % CARDS
CARD = ('<div class="fc-card" data-doi="{doi}"><button type="button" class="fr-ref-trigger" '
        'data-doi="{doi}">McKiernan et al. (2016)</button></div>')
PLAIN = '<div class="fc-card publication-item" data-doi="{doi}">McKiernan, E. C. (2016).</div>'


class ClusterPubCardsCheck(unittest.TestCase):
    def failures(self, body, cards=None, script=SCRIPT):
        with tempfile.TemporaryDirectory() as public:
            page = Path(public) / "clusters" / "cluster-6" / "index.html"
            page.parent.mkdir(parents=True)
            page.write_text(body + script, encoding="utf-8")
            if cards is not False:
                data = Path(public) / CARDS.lstrip("/")
                data.parent.mkdir(parents=True)
                data.write_text(json.dumps(cards if cards is not None else {"10.7554/elife.16800": {}}),
                                encoding="utf-8")
            return cluster_pub_cards.check(Site(public, []))

    def test_card_with_lower_case_key_passes(self):
        self.assertEqual(self.failures(CARD.format(doi="10.7554/elife.16800")), [])

    def test_plain_reference_without_a_card_passes(self):
        self.assertEqual(self.failures(PLAIN.format(doi="10.1000/xyz") + CARD.format(doi="10.7554/elife.16800")), [])

    def test_plain_reference_with_a_card_in_another_case_fails(self):
        self.assertEqual(self.failures(PLAIN.format(doi="10.7554/eLife.16800")),
                         ["clusters/cluster-6/index.html: 10.7554/eLife.16800 shows as a plain reference"])

    def test_card_or_button_with_original_case_fails(self):
        expected = ["clusters/cluster-6/index.html: card or button data-doi 10.7554/eLife.16800 "
                    "does not use the card key"]
        self.assertEqual(self.failures(CARD.format(doi="10.7554/eLife.16800")), expected)
        for cls in ("fr-bookmark-btn", "fc-vote-btn"):
            body = CARD.format(doi="10.7554/elife.16800") + '<button class="%s" data-doi="10.7554/eLife.16800">' % cls
            self.assertEqual(self.failures(body), expected, cls)

    def test_missing_pages_cards_or_references_fail(self):
        with tempfile.TemporaryDirectory() as public:
            self.assertEqual(cluster_pub_cards.check(Site(public, [])), ["clusters/ (no cluster pages found)"])
        self.assertEqual(self.failures(CARD.format(doi="10.7554/elife.16800"), script=""),
                         ["clusters/ (no publication cards file found)"])
        self.assertEqual(self.failures(CARD.format(doi="10.7554/elife.16800"), cards=False),
                         ["clusters/ (no publication cards file found)"])
        self.assertEqual(self.failures(CARD.format(doi="10.7554/elife.16800"), cards={}),
                         ["data/pub_cards.abc123.json (no publication cards)"])
        self.assertEqual(self.failures("<p>No publications listed.</p>"),
                         ["clusters/ (no references with a DOI found)"])


if __name__ == "__main__":
    unittest.main()

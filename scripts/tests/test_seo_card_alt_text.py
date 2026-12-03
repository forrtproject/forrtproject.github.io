import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seo_checks import card_alt_text  # noqa: E402
from seo_checks._site import Site, page_from_html  # noqa: E402


def card_failures(alt):
    """The check on one listing page holding the post's card image."""
    html = "<html><body><img src='%s_hu_1.webp' alt='%s'></body></html>" % (card_alt_text.ALT_TEXT_CARD_IMAGE, alt)
    return card_alt_text.check(Site("", [page_from_html(html)]))


class CardAltTextCheck(unittest.TestCase):
    def test_supplied_alt_text_passes(self):
        self.assertEqual(card_failures("Bronfenbrenner ecological systems model"), [])

    def test_fallback_alt_text_fails(self):
        for alt in ("Featured image for From Awareness to Action", "From Awareness to Action"):
            with self.subTest(alt):
                self.assertEqual(card_failures(alt), ["index.html"])


if __name__ == "__main__":
    unittest.main()

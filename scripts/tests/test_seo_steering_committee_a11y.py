import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seo_checks import steering_committee_a11y  # noqa: E402
from seo_checks._site import Site  # noqa: E402


def failures(html):
    """The check on a steering committee page with this HTML (None: no page)."""
    with tempfile.TemporaryDirectory() as public:
        if html is not None:
            page = Path(public) / steering_committee_a11y.SC_PAGE
            page.parent.mkdir(parents=True)
            page.write_text(html, encoding="utf-8")
        return steering_committee_a11y.check(Site(public, []))


CARD = '<button type=button class="sc-card" onclick="openModal(\'a\')"><span class=sc-card-name>A</span></button>'
CLOSE = '<button type=button class=sc-close-btn aria-label="Close profile"><svg aria-hidden=true></svg></button>'
DIALOG = '<div class="sc-modal-backdrop" role="dialog">%s</div>'


class SteeringCommitteeA11yCheck(unittest.TestCase):
    def test_button_cards_and_named_close_buttons_pass(self):
        self.assertEqual(failures(CARD * 2 + (DIALOG % CLOSE) * 2), [])

    def test_div_cards_fail(self):
        result = failures('<div class="sc-card" onclick="openModal(\'a\')"></div>' * 3 + DIALOG % CLOSE)
        self.assertEqual(len(result), 1)
        self.assertIn("<div>, not <button>, 3 times", result[0])

    def test_unnamed_close_button_fails(self):
        for close in ('<button class="sc-close-btn"><svg></svg></button>',
                      '<button class="sc-close-btn" aria-label=" "><svg></svg></button>'):
            with self.subTest(close):
                self.assertIn("no aria-label", failures(CARD + DIALOG % close)[0])

    def test_missing_or_non_button_close_fails(self):
        self.assertIn("2 profiles but 1 close buttons", failures(CARD + DIALOG % CLOSE + DIALOG % "")[0])
        result = failures(CARD + DIALOG % '<span class="sc-close-btn" aria-label="Close profile"></span>')
        self.assertIn("<span>, not <button>", result[0])

    def test_missing_page_or_cards_fails(self):
        self.assertIn("not found", failures(None)[0])
        self.assertIn("no member cards", failures("<p>Steering Committee</p>")[0])


if __name__ == "__main__":
    unittest.main()

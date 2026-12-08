import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seo_checks import publication_area_names  # noqa: E402
from seo_checks._site import Site  # noqa: E402

CARD = ('<div class="pub-card" data-type="Publications" data-area="%s" data-focus="x">'
        '<span class="pub-pill pub-pill-area pill-x">%s</span></div>')
BUTTON = '<button type="button" class="filter-pill" data-group="focus" data-value="x" data-area="%s">%s</button>'


def run_check(html):
    with tempfile.TemporaryDirectory() as public:
        (Path(public) / "publications").mkdir()
        (Path(public) / "publications" / "index.html").write_text(html, encoding="utf-8")
        return publication_area_names.check(Site(public, []))


class PublicationAreaNamesCheck(unittest.TestCase):
    def test_area_names_pass(self):
        html = (BUTTON % ("res", "Metascience &amp; Research") + BUTTON % ("edu", "Education &amp; Pedagogy")
                + CARD % ("jus", "Social Justice &amp; DEIA") + CARD % ("com", "Community &amp; Sustainability"))
        self.assertEqual(run_check(html), [])

    def test_category_name_on_filter_fails(self):
        self.assertEqual(len(run_check(BUTTON % ("res", "Meta-research and scientific reform"))), 1)

    def test_category_name_on_card_fails(self):
        html = CARD % ("res", "Meta-Research &amp; Scientific Reform") + CARD % ("edu", "Education &amp; Pedagogy")
        self.assertEqual(run_check(html), ["publications/index.html (card res: Meta-Research & Scientific Reform)"])

    def test_minified_markup_fails(self):
        html = ('<button type=button class=filter-pill data-group=focus data-value=x data-area=res>Meta-research</button>'
                '<div class=pub-card data-type=Publications data-area=jus data-focus=x>'
                '<span class="pub-pill pub-pill-area pill-x">Equity</span></div>')
        self.assertEqual(run_check(html), ["publications/index.html (filter res: Meta-research)",
                                           "publications/index.html (card jus: Equity)"])

    def test_minified_markup_passes(self):
        html = ('<button type=button class=filter-pill data-area=res>Metascience &amp; Research</button>'
                '<div class=pub-card data-area=jus><span class="pub-pill pub-pill-area pill-x">Social Justice &amp; DEIA</span></div>')
        self.assertEqual(run_check(html), [])

    def test_missing_page_passes(self):
        with tempfile.TemporaryDirectory() as public:
            self.assertEqual(publication_area_names.check(Site(public, [])), [])


if __name__ == "__main__":
    unittest.main()

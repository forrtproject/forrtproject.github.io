import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seo_checks import publication_area_names  # noqa: E402
from seo_checks._site import Site  # noqa: E402

CARD = ('<div class="pub-card" data-type="Publications" data-area="%s" data-focus="%s">'
        '<span class="pub-pill pub-pill-area pill-x">%s</span></div>')
PLAIN_CARD = '<div class="pub-card" data-type="Publications" data-focus="%s">%s</div>'
BUTTON = ('<button type="button" class="filter-pill" data-group="focus" data-value="%s" data-area="%s">%s</button>')
RES = "Metascience &amp; Research"


def run_check(html):
    with tempfile.TemporaryDirectory() as public:
        (Path(public) / "publications").mkdir()
        (Path(public) / "publications" / "index.html").write_text(html, encoding="utf-8")
        return publication_area_names.check(Site(public, []))


class PublicationAreaNamesCheck(unittest.TestCase):
    def test_area_names_pass(self):
        html = (BUTTON % ("all", "", "All areas") + BUTTON % (RES, "res", RES)
                + BUTTON % ("Education &amp; Pedagogy", "edu", "Education &amp; Pedagogy")
                + CARD % ("jus", "Social Justice &amp; DEIA", "Social Justice &amp; DEIA")
                + CARD % ("com", "Community &amp; Sustainability", "Community &amp; Sustainability"))
        self.assertEqual(run_check(html), [])

    def test_uncategorised_card_passes(self):
        self.assertEqual(run_check(PLAIN_CARD % ("uncategorized", "")), [])

    def test_old_category_fails(self):
        # An old value gets no colour from the template, so its card has no data-area.
        html = PLAIN_CARD % ("Meta-Research &amp; Scientific Reform",
                             '<span class="pub-pill pub-pill-area pill-x">Meta-Research &amp; Scientific Reform</span>')
        self.assertEqual(run_check(html), ["publications/index.html (card with category "
                                           "Meta-Research & Scientific Reform, not one of the four areas)"])

    def test_other_name_on_filter_fails(self):
        self.assertEqual(run_check(BUTTON % (RES, "res", "Meta-research and scientific reform")),
                         ["publications/index.html (filter res: Meta-research and scientific reform "
                          "(filters on Metascience & Research))"])

    def test_filter_on_other_value_fails(self):
        self.assertEqual(len(run_check(BUTTON % ("Meta-Research &amp; Scientific Reform", "res", RES))), 1)

    def test_tag_in_wrong_colour_fails(self):
        html = CARD % ("edu", RES, RES)
        self.assertEqual(run_check(html), ["publications/index.html (card edu: Metascience & Research "
                                           "(filters on Metascience & Research))"])

    def test_minified_markup_fails(self):
        html = ('<button type=button class=filter-pill data-group=focus data-value=x data-area=res>Meta-research</button>'
                '<div class=pub-card data-type=Publications data-area=jus data-focus="Social Justice &amp; DEIA">'
                '<span class="pub-pill pub-pill-area pill-x">Equity</span></div>')
        self.assertEqual(run_check(html), ["publications/index.html (filter res: Meta-research (filters on x))",
                                           "publications/index.html (card jus: Equity "
                                           "(filters on Social Justice & DEIA))"])

    def test_minified_markup_passes(self):
        html = ('<button type=button class=filter-pill data-value="Metascience &amp; Research" data-area=res>'
                'Metascience &amp; Research</button>'
                '<div class=pub-card data-area=jus data-focus="Social Justice &amp; DEIA">'
                '<span class="pub-pill pub-pill-area pill-x">Social Justice &amp; DEIA</span></div>'
                '<div class=pub-card data-focus=uncategorized></div>')
        self.assertEqual(run_check(html), [])

    def test_missing_page_passes(self):
        with tempfile.TemporaryDirectory() as public:
            self.assertEqual(publication_area_names.check(Site(public, [])), [])


if __name__ == "__main__":
    unittest.main()

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seo_checks import visitors_page_titles  # noqa: E402
from seo_checks._site import Site, page_from_html  # noqa: E402


def visitors_failures(links, existing=("tags",), base_prefix=""):
    """The check on a Visitors page whose most-read list holds the given (href, text) links."""
    with tempfile.TemporaryDirectory() as public:
        for name in existing:
            (Path(public) / name).mkdir(parents=True)
            (Path(public) / name / "index.html").write_text("<html></html>", encoding="utf-8")
        if links is not None:
            page = Path(public) / "about" / "visitors"
            page.mkdir(parents=True)
            items = "".join('<li><a href="%s">%s</a><span class="vis-num">9</span></li>' % link for link in links)
            (page / "index.html").write_text('<ol class="vis-ranked vis-pages">%s</ol>' % items, encoding="utf-8")
        home = page_from_html("<link rel='canonical' href='https://forrt.org%s/'>" % base_prefix)
        return visitors_page_titles.check(Site(public, [home]))


class VisitorsPageTitlesCheck(unittest.TestCase):
    def test_titles_pass(self):
        self.assertEqual(visitors_failures([("/tags/", "Tags"), ("/", "Home page")]), [])

    def test_path_for_an_existing_page_fails(self):
        self.assertEqual(len(visitors_failures([("/tags/", "forrt.org/tags/")])), 1)
        self.assertEqual(len(visitors_failures([("/tags/", "/tags/")])), 1)

    def test_subfolder_preview_prefix_still_catches_raw_path(self):
        self.assertEqual(len(visitors_failures([("/rebrand-doors/tags/", "/tags/")], base_prefix="/rebrand-doors")), 1)
        self.assertEqual(visitors_failures([("/rebrand-doors/tags/", "Tags")], base_prefix="/rebrand-doors"), [])

    def test_path_for_a_missing_page_passes(self):
        self.assertEqual(visitors_failures([("/gone/", "/gone/")]), [])

    def test_missing_list_fails_and_empty_fallback_passes(self):
        with tempfile.TemporaryDirectory() as public:
            page = Path(public) / "about" / "visitors"
            page.mkdir(parents=True)
            (page / "index.html").write_text("<p>No list</p>", encoding="utf-8")
            self.assertIn("no list", visitors_page_titles.check(Site(public, []))[0])
            (page / "index.html").write_text('<p class="vis-note">No page views reported for this period yet.</p>', encoding="utf-8")
            self.assertEqual(visitors_page_titles.check(Site(public, [])), [])
        self.assertEqual(visitors_failures(None), [])


if __name__ == "__main__":
    unittest.main()

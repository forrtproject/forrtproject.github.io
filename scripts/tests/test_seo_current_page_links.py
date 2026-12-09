import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seo_checks import current_page_links  # noqa: E402
from seo_checks._site import Site, page_from_html  # noqa: E402

NAV = ('<nav class="primary" id="primaryNav"><button>About</button><div class="mega">'
       '<a href="/about/us"%s>About us</a><a href="/about/get-involved/#calendar">Calendar</a>'
       '<a href="https://example.org/">Elsewhere</a></div></nav>')
FOOTER = ('<footer class="site-foot"><div class="foot-top"><div><a class="brand" href="/">FORRT</a>'
          '<a class="more" href="/newsletters/">Subscribe</a></div>'
          '<div><h2>Take part</h2><a href="/newsletters/"%s>Newsletters</a></div></div>'
          '<div class="foot-legal"><a href="/newsletters/">Newsletters</a></div></footer>')
TERMS = ('<nav class="term-list" aria-label="List of terms"><ul>'
         '<li><a href="/glossary/english/p-value/"%s>p-value</a></li>'
         '<li><a href="/glossary/english/preregistration/"%s>Preregistration</a></li></ul></nav>')
CURRENT = ' aria-current="page"'


def minify(html):
    return html.replace('"', "")


def failures(pages):
    """Runs the check on {path: html}."""
    with tempfile.TemporaryDirectory() as public:
        parsed = []
        for path, html in pages.items():
            target = Path(public) / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(html, encoding="utf-8")
            parsed.append(page_from_html(html, path))
        return current_page_links.check(Site(public, parsed))


class CurrentPageLinksCheck(unittest.TestCase):
    def test_marks_own_link_only(self):
        pages = {
            "about/us/index.html": NAV % CURRENT + FOOTER % "",
            "newsletters/index.html": NAV % "" + FOOTER % CURRENT,
            "glossary/english/p-value/index.html": NAV % "" + TERMS % (CURRENT, "") + FOOTER % "",
        }
        self.assertEqual(failures(pages), [])
        self.assertEqual(failures({path: minify(html) for path, html in pages.items()}), [])

    def test_other_page_marked_fails(self):
        """A menu rendered for one page and cached for another."""
        page = "coc/index.html"
        self.assertEqual(failures({page: NAV % CURRENT + FOOTER % ""}), [page])
        self.assertEqual(failures({page: minify(NAV % CURRENT + FOOTER % "")}), [page])

    def test_own_link_unmarked_fails(self):
        for page, html in (("about/us/index.html", NAV % "" + FOOTER % ""),
                           ("newsletters/index.html", NAV % "" + FOOTER % ""),
                           ("glossary/english/preregistration/index.html", TERMS % ("", ""))):
            self.assertEqual(failures({page: minify(html)}), [page], page)

    def test_percent_encoded_term_matches_its_page(self):
        page = "glossary/arabic/مرجع/index.html"
        html = '<nav class=term-list><ul><li><a href=/glossary/arabic/%D9%85%D8%B1%D8%AC%D8%B9/ aria-current=page>x</a>'
        self.assertEqual(failures({page: html + "</ul></nav>"}), [])

    def test_pager_counts_as_its_list(self):
        html = '<nav id=primaryNav><a href=/resources aria-current=page>Resources</a></nav>'
        self.assertEqual(failures({"resources/page/3/index.html": html}), [])

    def test_section_link_and_footer_extras_are_never_current(self):
        """Calendar points into the page, and the brand, newsletter and legal links sit outside the menu columns."""
        self.assertEqual(failures({"about/get-involved/index.html": NAV % "" + FOOTER % ""}), [])
        self.assertEqual(failures({"index.html": FOOTER % ""}), [])


if __name__ == "__main__":
    unittest.main()

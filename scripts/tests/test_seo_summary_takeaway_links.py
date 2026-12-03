import sys
import unittest
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seo_checks import summary_takeaway_links  # noqa: E402
from seo_checks._site import Site, page_from_html  # noqa: E402


class SummaryTakeawayLinkCheck(unittest.TestCase):
    path = "summaries/open-reproducible/index.html"

    def check(self, link, after=""):
        html = '<ul class="summary-takeaways"><li>' + link + '</li></ul>' + after
        return summary_takeaway_links.check(Site("", [page_from_html(html, self.path)]))

    def test_google_redirect_fails(self):
        href = "https://www.google.com/url?q=https://example.org/paper&sa=D"
        self.assertEqual(self.check(f'<a href="{escape(href)}">Paper</a>'), [f"{self.path}: {href!r}"])

    def test_missing_or_placeholder_href_fails(self):
        self.assertEqual(self.check("<a>Paper</a>"), [f"{self.path}: ''"])
        for href in ("", "#", "#ZgotmplZ"):
            with self.subTest(href=href):
                self.assertEqual(self.check(f'<a href="{href}">Paper</a>'), [f"{self.path}: {href!r}"])

    def test_direct_links_pass(self):
        for href in ("https://example.org/paper", "#h.study", "/summaries/open-reproducible/#h.study"):
            with self.subTest(href=href):
                self.assertEqual(self.check(f'<a href="{href}">Paper</a>'), [])

    def test_other_links_are_ignored(self):
        self.assertEqual(self.check("Plain takeaway", '<ul><li><a href="#">Related paper</a></li></ul>'), [])


if __name__ == "__main__":
    unittest.main()

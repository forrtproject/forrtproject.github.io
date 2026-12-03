import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seo_checks import sitemap_noindex  # noqa: E402
from seo_checks._site import load_site  # noqa: E402


NOINDEX = "<html><head><meta name='robots' content='noindex, follow'></head></html>"
INDEXED = "<html><head></head></html>"
URLSET = ("<urlset xmlns='http://www.sitemaps.org/schemas/sitemap/0.9'>%s</urlset>")


def sitemap_failures(sitemap_locs, index=False, write_sitemap=True):
    """The check on a site with an indexed home page and a noindexed /authors/stub/.
    With index=True, sitemap.xml is an index of en/sitemap.xml, which write_sitemap=False
    leaves out; otherwise write_sitemap=False leaves out sitemap.xml itself."""
    with tempfile.TemporaryDirectory() as public:
        root = Path(public)
        (root / "authors" / "stub").mkdir(parents=True)
        (root / "index.html").write_text(INDEXED, encoding="utf-8")
        (root / "authors" / "stub" / "index.html").write_text(NOINDEX, encoding="utf-8")
        urls = "".join("<url><loc>https://forrt.org%s</loc></url>" % loc for loc in sitemap_locs)
        if index:
            (root / "sitemap.xml").write_text(
                "<sitemapindex xmlns='http://www.sitemaps.org/schemas/sitemap/0.9'>"
                "<sitemap><loc>https://forrt.org/en/sitemap.xml</loc></sitemap>"
                "</sitemapindex>", encoding="utf-8")
            if write_sitemap:
                (root / "en").mkdir()
                (root / "en" / "sitemap.xml").write_text(URLSET % urls, encoding="utf-8")
        elif write_sitemap:
            (root / "sitemap.xml").write_text(URLSET % urls, encoding="utf-8")
        return sitemap_noindex.check(load_site(public))


class SitemapNoindexCheck(unittest.TestCase):
    def test_indexed_pages_pass(self):
        self.assertEqual(sitemap_failures(["/"]), [])

    def test_noindexed_page_fails(self):
        self.assertEqual(sitemap_failures(["/", "/authors/stub/"]), ["/authors/stub/"])

    def test_sitemap_index_is_followed(self):
        self.assertEqual(sitemap_failures(["/authors/stub/"], index=True), ["/authors/stub/"])

    def test_missing_sitemap_fails(self):
        self.assertEqual(sitemap_failures([], write_sitemap=False), ["sitemap.xml (not found)"])

    def test_empty_sitemap_fails(self):
        for index in (False, True):
            with self.subTest(index=index):
                self.assertEqual(sitemap_failures([], index=index), ["sitemap.xml (lists no URLs)"])

    def test_missing_child_sitemap_fails(self):
        self.assertEqual(sitemap_failures([], index=True, write_sitemap=False),
                         ["en/sitemap.xml (not found)"])


if __name__ == "__main__":
    unittest.main()

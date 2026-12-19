"""Tests for check_seo_html.py and the non-trivial HTML checks in scripts/seo_checks/.

Run with python3 -m unittest discover -s scripts/tests -p 'test_check_seo_html.py'.
"""
import sys
import tempfile
import types
import unittest
from contextlib import redirect_stdout
from html import escape
from io import StringIO
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_seo_html as seo  # noqa: E402
from seo_checks import description_entities, learning_resource, share_image_metadata, sitemap_noindex  # noqa: E402
from seo_checks._site import Site, page_from_html  # noqa: E402


def stub(result):
    """A check module that always returns this result."""
    module = types.ModuleType("seo_checks.stub")
    module.__doc__ = "Stub check."
    module.check = lambda site: result
    return module


def run(checks, html="<h1>Home</h1>"):
    with tempfile.TemporaryDirectory() as public:
        (Path(public) / "index.html").write_text(html, encoding="utf-8")
        output = StringIO()
        with redirect_stdout(output):
            code = seo.main(public, checks)
    return code, output.getvalue()


class Runner(unittest.TestCase):
    def test_every_check_module_is_loaded(self):
        files = [p for p in seo.CHECKS_DIR.glob("*.py") if not p.name.startswith("_")]
        self.assertTrue(files)
        self.assertEqual(len(seo.load_checks()), len(files))

    def test_exit_code_follows_failures(self):
        self.assertEqual(run([stub([]), stub({"images": []})])[0], 0)
        code, output = run([stub([]), stub({"images": ["a.webp"]})])
        self.assertEqual(code, 1)
        self.assertIn("FAIL stub: Stub check.", output)
        self.assertIn("images: 1", output)

    def test_report_only_sections_never_fail(self):
        code, output = run([], "<meta name='description' content='See https://example.org'>")
        self.assertEqual(code, 0)
        self.assertIn("pages whose meta description contains a raw URL: 1", output)


class DescriptionURLReport(unittest.TestCase):
    def report(self, text, extra=""):
        page = page_from_html('<meta name="description" content="%s">%s' % (escape(text), extra))
        return seo.description_urls([page])

    def test_plain_domain_passes_and_raw_urls_are_listed(self):
        self.assertEqual(self.report("Visit forrt.org"), [])
        for text in ("See https://example.org", "Read forrt.org/resources/"):
            with self.subTest(text=text):
                self.assertEqual(self.report(text), ["index.html"])

    def test_nonindexable_descriptions_are_not_listed(self):
        for exclusion in ("<meta name='robots' content='noindex'>",
                          "<meta http-equiv='refresh' content='0;url=/other/'>",
                          "<link rel='canonical' href='https://example.org/other/'>"):
            with self.subTest(exclusion=exclusion):
                self.assertEqual(self.report("See https://example.org", exclusion), [])


class CoreChecks(unittest.TestCase):
    def test_description_entities_flags_double_escaped_only(self):
        ok = page_from_html('<meta name=description content="A &amp; B &notanentity; &ldquo;ok&rdquo;">')
        bad = page_from_html('<meta name=description content="&amp;ldquo;double&amp;rdquo;">')
        self.assertEqual(description_entities.check(Site("", [ok])), [])
        self.assertEqual(len(description_entities.check(Site("", [bad]))), 1)

    def test_sitemap_noindex_follows_index_and_flags_noindexed_urls(self):
        with tempfile.TemporaryDirectory() as public:
            root = Path(public)
            (root / "sitemap.xml").write_text(
                '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                '<sitemap><loc>https://forrt.org/sub.xml</loc></sitemap></sitemapindex>',
                encoding="utf-8",
            )
            (root / "sub.xml").write_text(
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                '<url><loc>https://forrt.org/ok/</loc></url>'
                '<url><loc>https://forrt.org/hidden/</loc></url></urlset>',
                encoding="utf-8",
            )
            pages = [
                page_from_html("<h1>OK</h1>", "ok/index.html"),
                page_from_html("<meta name=robots content=noindex><h1>Hidden</h1>", "hidden/index.html"),
            ]
            self.assertEqual(sitemap_noindex.check(Site(public, pages)), ["/hidden/"])

    def test_share_image_metadata_checks_matching_url_type_and_dims(self):
        tags = [
            "<meta property=og:image content=https://forrt.org/img.png>",
            "<meta property=og:image:type content=image/png>",
            "<meta property=og:image:width content=1200>",
            "<meta property=og:image:height content=630>",
            "<meta name=twitter:image content=https://forrt.org/img.png>",
        ]
        self.assertEqual(share_image_metadata.check(Site("", [page_from_html("".join(tags))])), [])
        for missing in range(1, len(tags)):
            with self.subTest(omitted=tags[missing]):
                broken = page_from_html("".join(t for i, t in enumerate(tags) if i != missing))
                self.assertEqual(len(share_image_metadata.check(Site("", [broken]))), 1)

    def test_learning_resource_flags_placeholders_and_invalid_json(self):
        good = page_from_html(
            '<script type=application/ld+json>{"@type":"LearningResource","name":"Guide","url":"https://forrt.org/r/"}</script>',
            "curated_resources/guide/index.html",
        )
        self.assertEqual(learning_resource.check(Site("", [good])), [])
        for html in (
            '<script type=application/ld+json>{"@type":"LearningResource","name":"Guide","url":"https://forrt.org/r/","author":"NA"}</script>',
            "<script type=application/ld+json>{not json</script>",
        ):
            with self.subTest(html=html):
                bad = page_from_html(html, "curated_resources/bad/index.html")
                self.assertEqual(len(learning_resource.check(Site("", [bad]))), 1)


if __name__ == "__main__":
    unittest.main()

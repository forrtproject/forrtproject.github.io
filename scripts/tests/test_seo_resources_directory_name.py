import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seo_checks import resources_directory_name  # noqa: E402
from seo_checks._site import Site  # noqa: E402


def directory(title="Curated Resources", og="Curated Resources", h1="Curated Resources", crumb="Curated Resources",
              lede="1,486 open scholarship resources for teaching and learning."):
    return (f'<title>{title} | FORRT</title><meta property="og:title" content="{og} | FORRT">'
            f'<nav class="crumbs"><a href="/">Home</a> / <span aria-current="page">{crumb}</span></nav><h1>{h1}</h1>'
            + (f'<p class="lede">{lede}</p>' if lede is not None else ""))


def home(heading="Resources by topic"):
    return f'<h1>FORRT</h1><section><h2 id="topics-h">{heading}</h2></section>'


def resource(back="Curated Resources"):
    return f'<nav class="crumbs"><a href="/">Home</a> / <a href="/resources/">{back}</a></nav><h1>A resource</h1>'


def minified(page):
    """Drop quotes from attribute values that need none, as hugo --minify does in deploy.yaml."""
    return re.sub(r'="([^"\s=<>`\']+)"', r"=\1", page)


class ResourcesDirectoryNameCheck(unittest.TestCase):
    def failures(self, pages):
        pages = {"index.html": home(), **pages}
        with tempfile.TemporaryDirectory() as public:
            for path, body in pages.items():
                page = Path(public) / path
                page.parent.mkdir(parents=True, exist_ok=True)
                page.write_text(body, encoding="utf-8")
            return resources_directory_name.check(Site(public, []))

    def test_one_name_passes(self):
        self.assertEqual(self.failures({"resources/index.html": directory(),
                                        "curated_resources/a/index.html": resource()}), [])

    def test_minified_build_passes(self):
        pages = {"index.html": minified(home()), "resources/index.html": minified(directory()),
                 "curated_resources/a/index.html": minified(resource())}
        self.assertIn("<nav class=crumbs>", pages["curated_resources/a/index.html"])
        self.assertEqual(self.failures(pages), [])

    def test_minified_build_with_another_name_fails(self):
        self.assertEqual(self.failures({"resources/index.html": minified(directory()),
                                        "curated_resources/a/index.html": minified(resource("Teaching resources"))}),
                         ["curated_resources/a/index.html"])

    def test_any_other_name_on_the_directory_fails(self):
        for changed in ({"title": "Resources"}, {"og": "Resources"}, {"h1": "Teaching resources"},
                        {"crumb": "Teaching resources"}):
            self.assertEqual(self.failures({"resources/index.html": directory(**changed)}),
                             ["resources/index.html"], changed)

    def test_resource_breadcrumb_with_another_name_fails(self):
        self.assertEqual(self.failures({"resources/index.html": directory(),
                                        "curated_resources/a/index.html": resource("Teaching resources")}),
                         ["curated_resources/a/index.html"])

    def test_resource_without_a_link_back_fails(self):
        page = '<nav class="crumbs"><a href="/">Home</a> / <a href="/elsewhere/">Curated Resources</a></nav>'
        self.assertEqual(self.failures({"resources/index.html": directory(),
                                        "curated_resources/a/index.html": page}),
                         ["curated_resources/a/index.html"])

    def test_lede_for_teaching_alone_fails(self):
        lede = "A curated collection of 1,486 open scholarship resources for teaching."
        self.assertEqual(self.failures({"resources/index.html": directory(lede=lede)}), ["resources/index.html"])

    def test_missing_lede_fails(self):
        self.assertEqual(self.failures({"resources/index.html": directory(lede=None)}), ["resources/index.html"])

    def test_home_topics_heading(self):
        self.assertEqual(self.failures({"resources/index.html": directory()}), [])
        for page in (home("Teaching resources by topic"), "<h1>FORRT</h1>"):
            self.assertEqual(self.failures({"index.html": page, "resources/index.html": directory()}),
                             ["index.html"], page)

    def test_no_directory_passes(self):
        self.assertEqual(self.failures({}), [])


if __name__ == "__main__":
    unittest.main()

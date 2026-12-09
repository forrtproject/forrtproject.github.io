import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seo_checks import disciplines_kind_colours  # noqa: E402
from seo_checks._site import Site  # noqa: E402

SWATCH = '<li><span class="disc-key" style="--k:%s">Open Data</span></li>'
BAR = '<i style="--k:%s;flex:3"></i>'
BADGE = '<span class="badge disciplines-category-badge" style="background:%s;color:#fff;">Open Data</span>'


def run_check(html, css=None):
    with tempfile.TemporaryDirectory() as public:
        if css:
            (Path(public) / "css").mkdir()
            (Path(public) / "css" / "doors.min.css").write_text(css, encoding="utf-8")
        (Path(public) / "disciplines").mkdir()
        (Path(public) / "disciplines" / "index.html").write_text(html, encoding="utf-8")
        return disciplines_kind_colours.check(Site(public, []))


class DisciplinesKindColoursCheck(unittest.TestCase):
    def test_kind_tokens_pass(self):
        self.assertEqual(run_check(SWATCH % "var(--kind-data)" + BAR % "var(--kind-data)" + BADGE % "var(--kind-data)"), [])

    def test_area_colour_on_swatch_fails(self):
        self.assertEqual(run_check(SWATCH % "var(--res)"), ["disciplines/index.html (var(--res))"])

    def test_area_colour_on_bar_fails(self):
        self.assertEqual(run_check(BAR % "var(--edu)"), ["disciplines/index.html (var(--edu))"])

    def test_area_colour_on_badge_fails(self):
        self.assertEqual(run_check(BADGE % "var(--jus)"), ["disciplines/index.html (var(--jus))"])
        self.assertEqual(run_check(BADGE % "var(--com)"), ["disciplines/index.html (var(--com))"])

    def test_kind_token_aliasing_an_area_colour_fails(self):
        css = ":root{--kind-data:var(--kind-x);--kind-x:var(--res);--kind-methods:#7a5600}"
        self.assertEqual(run_check(SWATCH % "var(--kind-data)", css), ["disciplines/index.html (var(--kind-data))"])
        self.assertEqual(run_check(SWATCH % "var(--kind-methods)", css), [])

    def test_kind_token_with_an_area_colour_value_fails(self):
        css = ":root{--res:#005a87;--kind-data:#005A87;--kind-methods:#7a5600}"
        self.assertEqual(run_check(BAR % "var(--kind-data)", css), ["disciplines/index.html (var(--kind-data))"])
        self.assertEqual(run_check(BAR % "#005a87", css), ["disciplines/index.html (#005a87)"])
        self.assertEqual(run_check(BAR % "var(--kind-methods)", css), [])

    def test_minified_markup_fails(self):
        html = ('<span class=disc-key style=--k:var(--res)>Open Data</span><i style=--k:var(--edu);flex:3></i>'
                '<span class="badge disciplines-category-badge" style=background:var(--jus);color:#fff>Open Data</span>')
        self.assertEqual(run_check(html), ["disciplines/index.html (var(--edu))", "disciplines/index.html (var(--jus))",
                                           "disciplines/index.html (var(--res))"])

    def test_missing_page_passes(self):
        with tempfile.TemporaryDirectory() as public:
            self.assertEqual(disciplines_kind_colours.check(Site(public, [])), [])


if __name__ == "__main__":
    unittest.main()

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seo_checks import games_portal_about  # noqa: E402
from seo_checks._site import Site  # noqa: E402

ABOUT_D = '<details class="collection-about"><summary>About the portal</summary></details>'
FIELDS_D = '<details class="collection-about"><summary>What each field means</summary></details>'
ABOUT = '<div class="games-about">' + ABOUT_D + FIELDS_D + '</div>'
ONLY_ABOUT = '<div class="games-about">' + ABOUT_D + '</div>'
HEADING = '<section class="collection-note games-note"><h2 id="games-add">Add a game or tell us about one</h2></section>'
OLD = ('<section class="collection-note games-note"><h2 id="games-add">Add a game or tell us about one</h2>'
       + ABOUT_D + FIELDS_D + '</section>')
FIELDS_LEFT_BEHIND = (ONLY_ABOUT + '<section class="collection-note games-note"><h2 id="games-add">Add a game or tell us about one</h2>'
                      + FIELDS_D + '</section>')


class GamesPortalAboutCheck(unittest.TestCase):
    def failures(self, body):
        with tempfile.TemporaryDirectory() as public:
            if body is not None:
                page = Path(public) / "open-research-games-portal" / "index.html"
                page.parent.mkdir(parents=True)
                page.write_text(body, encoding="utf-8")
            return games_portal_about.check(Site(public, []))

    def test_about_before_heading_passes(self):
        self.assertEqual(self.failures(ABOUT + HEADING), [])

    def test_about_under_heading_or_either_missing_fails(self):
        for body in (OLD, HEADING + ABOUT, HEADING, ABOUT, '<div class="games-about"></div>' + OLD, FIELDS_LEFT_BEHIND):
            self.assertEqual(self.failures(body), ["open-research-games-portal/index.html"], body)

    def test_minified_build_is_read(self):
        """deploy.yaml builds with --minify, which drops the attribute quotes."""
        minified = (ABOUT + HEADING).replace('"', "")
        self.assertEqual(self.failures(minified), [])
        self.assertEqual(self.failures(OLD.replace('"', "")), ["open-research-games-portal/index.html"])

    def test_no_portal_passes(self):
        self.assertEqual(self.failures(None), [])


if __name__ == "__main__":
    unittest.main()

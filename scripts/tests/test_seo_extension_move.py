import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seo_checks import extension_move  # noqa: E402
from seo_checks._site import load_site  # noqa: E402


MOVED = ("<link rel='canonical' href='https://forrt.org/forrt-ore/'>"
         "<meta http-equiv='refresh' content='0; url=https://forrt.org/forrt-ore/'>"
         "<a href='https://forrt.org/forrt-ore/'>Continue</a>")
PREVIEW_TAGS = extension_move.CARD_METADATA


def preview_meta(key, value):
    attribute = "property" if key.startswith("og:") else "name"
    return f"<meta {attribute}='{key}' content='{value}'>"


PREVIEW = "".join(preview_meta(key, value) for key, value in PREVIEW_TAGS.items())


def move_failures(page=MOVED + PREVIEW, robots="User-agent: *\nAllow: /\n"):
    """The check on a build with this old extension page and robots.txt (None: no file)."""
    with tempfile.TemporaryDirectory() as public:
        if page is not None:
            path = Path(public) / "chromium-extension" / "index.html"
            path.parent.mkdir()
            path.write_text(page, encoding="utf-8")
        if robots is not None:
            (Path(public) / "robots.txt").write_text(robots, encoding="utf-8")
        return extension_move.check(load_site(public))


class ExtensionMoveCheck(unittest.TestCase):
    def test_redirect_passes(self):
        self.assertEqual(move_failures(), [])

    def test_missing_or_incomplete_redirect_fails(self):
        self.assertIn("missing instant redirect", move_failures(page=None)[0])
        for part in MOVED.split("><"):
            with self.subTest(part):
                self.assertIn("missing instant redirect", move_failures(MOVED.replace(part, "br") + PREVIEW)[0])

    def test_missing_link_preview_fails(self):
        for key, value in PREVIEW_TAGS.items():
            with self.subTest(key):
                page = MOVED + PREVIEW.replace(preview_meta(key, value), "")
                self.assertIn("link preview", move_failures(page)[0])

    def test_wrong_link_preview_fails(self):
        cases = (
            {"og:title": "FORRT", "twitter:title": "FORRT"},
            {"og:description": "A FORRT project", "twitter:description": "A FORRT project"},
            {"og:image": "https://forrt.org/other.png"},
            {"twitter:image": "https://forrt.org/other.png"},
            {"og:image:type": "image/jpeg"},
            {"og:image:width": "600"},
            {"og:image:height": "315"},
        )
        for tags in cases:
            with self.subTest(tags=tags):
                preview = "".join(preview_meta(key, value) for key, value in (PREVIEW_TAGS | tags).items())
                self.assertEqual(move_failures(MOVED + preview),
                                 ["chromium-extension/index.html (link preview does not show the FORRT ORE card)"])

    def test_staging_must_not_replace_the_extension_site(self):
        robots = "User-agent: *\nDisallow: /\n"
        self.assertIn("staging build", move_failures(robots=robots)[0])
        self.assertEqual(move_failures(page=None, robots=robots), [])

    def test_missing_robots_or_retired_sitemap_fails(self):
        self.assertEqual(move_failures(robots=None), ["robots.txt (missing)"])
        self.assertEqual(move_failures(robots="Sitemap: https://forrt.org/chromium-extension/sitemap.xml\n"),
                         ["robots.txt (lists the retired extension sitemap)"])


if __name__ == "__main__":
    unittest.main()

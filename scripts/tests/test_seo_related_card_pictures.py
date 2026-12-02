import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seo_checks import related_card_pictures  # noqa: E402
from seo_checks._site import Site, page_from_html  # noqa: E402


def card(folder, whole):
    return '<div class="ac-thumb%s"><img src="/%s/featured_hu_1.webp" alt=""></div>' % (" ec-thumb-whole" if whole else "", folder)


def picture_failures(listed_whole, related_whole, section="post"):
    """The check on a section list and an article whose related card shows the same picture."""
    pages = [page_from_html(card("post/a", listed_whole), section + "/index.html"),
             page_from_html(card("post/a", related_whole), section + "/b/index.html")]
    return related_card_pictures.check(Site("", pages))


class RelatedCardPicturesCheck(unittest.TestCase):
    def test_same_treatment_passes(self):
        for whole in (False, True):
            with self.subTest(whole=whole):
                self.assertEqual(picture_failures(whole, whole), [])

    def test_different_treatment_fails(self):
        for section in ("post", "educators-corner"):
            with self.subTest(section):
                self.assertEqual(picture_failures(True, False, section), [section + "/b/index.html"])
                self.assertEqual(picture_failures(False, True, section), [section + "/b/index.html"])

    def test_other_sections_are_ignored(self):
        self.assertEqual(picture_failures(True, False, "pedagogies"), [])


if __name__ == "__main__":
    unittest.main()

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seo_checks import disciplines_field_list  # noqa: E402
from seo_checks._site import load_site  # noqa: E402


def _site(public, body):
    page = Path(public) / "disciplines" / "index.html"
    page.parent.mkdir(parents=True)
    page.write_text(f"<!doctype html><html><body>{body}</body></html>", encoding="utf-8")
    return load_site(public)


class DisciplinesFieldListCheck(unittest.TestCase):
    def test_bricks_alone_pass(self):
        with tempfile.TemporaryDirectory() as public:
            site = _site(public, '<nav class="disc-fields"><ul><li><a href="#field-1">Natural Sciences</a></li></ul></nav>')
            self.assertEqual(disciplines_field_list.check(site), [])

    def test_side_list_and_drawer_button_fail(self):
        with tempfile.TemporaryDirectory() as public:
            site = _site(public, '<div id="clusters-sidebar"></div><button id="clusters-mobile-toggle"></button>')
            failures = disciplines_field_list.check(site)
            self.assertEqual(len(failures), 2)
            self.assertIn("#clusters-sidebar", failures[0])

    def test_missing_page_is_not_a_failure(self):
        with tempfile.TemporaryDirectory() as public:
            self.assertEqual(disciplines_field_list.check(load_site(public)), [])


if __name__ == "__main__":
    unittest.main()

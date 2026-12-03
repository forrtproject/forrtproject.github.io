import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seo_checks import native_google_forms  # noqa: E402


class NativeFormCheck(unittest.TestCase):
    def failures(self, html):
        with tempfile.TemporaryDirectory() as public:
            (Path(public) / "index.html").write_text(html, encoding="utf-8")
            return native_google_forms.embedded_form_failures(public, ["abc"])

    def test_native_form_passes(self):
        self.assertEqual(self.failures('<form action="https://docs.google.com/forms/d/e/abc/formResponse">'), [])

    def test_embedded_form_fails(self):
        for attribute in ("data-embed-src", "src"):
            with self.subTest(attribute):
                html = '<div %s="https://docs.google.com/forms/d/e/abc/viewform?embedded=true">' % attribute
                self.assertEqual(len(self.failures(html)), 1)

    def test_link_to_the_google_form_passes(self):
        self.assertEqual(self.failures('<a href="https://docs.google.com/forms/d/e/abc/viewform">Open</a>'), [])

    def test_the_sites_form_definitions_are_found(self):
        self.assertTrue(native_google_forms.native_google_form_ids())


if __name__ == "__main__":
    unittest.main()

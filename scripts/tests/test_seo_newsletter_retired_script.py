import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seo_checks import newsletter_retired_script  # noqa: E402
from seo_checks._site import Site, page_from_html  # noqa: E402


class NewsletterRetiredScriptCheck(unittest.TestCase):
    def check(self, src):
        return newsletter_retired_script.check(Site("", [page_from_html('<script src="%s"></script>' % src)]))

    def test_retired_script_fails(self):
        self.assertEqual(self.check("/js/newsletter.js"), ["index.html"])

    def test_other_scripts_pass(self):
        self.assertEqual(self.check("/js/newsletter-form.js"), [])


if __name__ == "__main__":
    unittest.main()

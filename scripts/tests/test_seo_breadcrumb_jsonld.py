import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seo_checks import breadcrumb_jsonld  # noqa: E402
from seo_checks._site import Site, page_from_html  # noqa: E402

URL = "https://forrt.org/about/"


def failures(name):
    """The check on a page whose last breadcrumb has this name."""
    data = {"@type": "BreadcrumbList", "itemListElement": [
        {"position": 1, "name": "FORRT", "item": "https://forrt.org/"}, {"position": 2, "name": name, "item": URL}]}
    html = '<link rel="canonical" href="%s"><script type="application/ld+json">%s</script>' % (URL, json.dumps(data))
    return breadcrumb_jsonld.check(Site("", [page_from_html(html, "about/index.html")]))


class BreadcrumbJsonldCheck(unittest.TestCase):
    def test_valid_list_passes(self):
        self.assertEqual(failures("About"), [])

    def test_malformed_name_fails_without_crashing(self):
        for name in ([], {"@value": "About"}):
            with self.subTest(name=name):
                self.assertEqual(failures(name), ["about/index.html (invalid name)"])


if __name__ == "__main__":
    unittest.main()

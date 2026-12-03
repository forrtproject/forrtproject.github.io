import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seo_checks import empty_network_icon  # noqa: E402
from seo_checks._site import Site, page_from_html  # noqa: E402


def icon_failures(html):
    return empty_network_icon.check(Site("", [page_from_html("<html><body>%s</body></html>" % html)]))


class EmptyNetworkIconCheck(unittest.TestCase):
    def test_empty_network_icon_is_flagged(self):
        self.assertEqual(icon_failures('<ul class="network-icon"></ul>'), ["index.html"])

    def test_populated_network_icon_passes(self):
        self.assertEqual(icon_failures('<ul class="network-icon"><li><a href="https://example.org">x</a></li></ul>'), [])

    def test_no_network_icon_passes(self):
        self.assertEqual(icon_failures("<p>Hello</p>"), [])


if __name__ == "__main__":
    unittest.main()

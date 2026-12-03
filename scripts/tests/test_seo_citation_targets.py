import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seo_checks import citation_targets  # noqa: E402
from seo_checks._site import Site, page_from_html  # noqa: E402


class CitationTargetCheck(unittest.TestCase):
    def check(self, html):
        return citation_targets.check(Site("", [page_from_html(html, "example/index.html")]))

    def test_reference_after_citation(self):
        self.assertEqual(self.check('<a class="cite" href="#ref-Key" data-cite="Key">Author, 2020</a>'
                                    '<li id="ref-Key" data-reference="Key">Reference</li>'), [])

    def test_missing_data_reference_or_mismatched_key_fails(self):
        self.assertTrue(self.check('<a class="cite" href="#ref-Key" data-cite="Key">Author, 2020</a>'
                                   '<li id="ref-Key">Reference</li>'))
        self.assertTrue(self.check('<a class="cite" href="#ref-Key" data-cite="Other">Author, 2020</a>'
                                   '<li id="ref-Key" data-reference="Other">Reference</li>'))

    def test_missing_reference_or_nonlocal_link(self):
        for href in ('#ref-Unknown', '/other/#ref-Key', '#Key', ''):
            with self.subTest(href):
                self.assertTrue(self.check('<a class="other cite" href="%s">Citation</a>'
                                           '<li id="ref-Key">Reference</li>' % href))

    def test_bare_attributes_do_not_crash(self):
        self.assertEqual(self.check('<a class href="#x">Link</a><h2 class>Heading</h2>'), [])
        self.assertEqual(self.check('<a class="cite" href data-cite>Citation</a>'), ["example/index.html (missing href)"])

    def test_other_links_are_ignored(self):
        self.assertEqual(self.check('<a href="#elsewhere">Link</a>'), [])

    def test_truncated_parenthetical_doi_in_data_source_fails(self):
        self.assertEqual(self.check('<li id="ref-K" data-reference="K" data-source="https://doi.org/10.1002/(SICI)1099">Ref <a href="https://doi.org/10.1002/(SICI)1099">DOI</a></li>'), [])
        self.assertTrue(self.check('<li id="ref-K" data-reference="K" data-source="https://doi.org/10.1002/(SICI">Ref</li>'))
        self.assertTrue(self.check('<li id="ref-K" data-reference="K" data-source="https://doi.org/10.1002/">Ref <a href="https://doi.org/10.1002/(SICI)1099">DOI</a></li>'))
        self.assertTrue(self.check('<li id="ref-K" data-reference="K" data-source="https://doi.org/10.1002/">Ref https://doi.org/10.1002/(SICI)1099</li>'))


if __name__ == "__main__":
    unittest.main()

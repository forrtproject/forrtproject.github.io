import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seo_checks import flora_citation  # noqa: E402
from seo_checks._site import Site  # noqa: E402


def flora_failures(html):
    """The check on a FLoRA page with this HTML (None: no page)."""
    with tempfile.TemporaryDirectory() as public:
        if html is not None:
            page = Path(public) / flora_citation.FLORA_PAGE
            page.parent.mkdir(parents=True)
            page.write_text(html, encoding="utf-8")
        return flora_citation.check(Site(public, []))


class FloraCitationCheck(unittest.TestCase):
    TITLE = "Azevedo, F. (2026). FORRT Library of Reproduction and Replication Attempts (FLoRA) [Data set]. "
    OSF = 'OSF. <a href="https://doi.org/10.17605/OSF.IO/9R62X">https://doi.org/10.17605/OSF.IO/9R62X</a>'
    ZENODO = 'Zenodo. <a href=https://doi.org/10.5281/zenodo.24461022>https://doi.org/10.5281/zenodo.24461022</a>'

    def test_citation_passes_whichever_doi_it_links(self):
        for doi in (self.OSF, self.ZENODO):
            with self.subTest(doi):
                self.assertEqual(flora_failures("<p>Wallrich, L.*, ... %s%s</p>" % (self.TITLE, doi)), [])

    def test_missing_citation_or_page_fails(self):
        self.assertIn("DOI", flora_failures("<p>How to cite:</p>")[0])
        self.assertIn("DOI", flora_failures("<p>%sOSF.</p><p><a href='https://doi.org/10.1/x'>other</a></p>" % self.TITLE.replace("(FLoRA)", "(FLoRA)" + " x" * 200))[0])
        self.assertIn("DOI", flora_failures("<p>See https://doi.org/10.5281/zenodo.24461022</p>")[0])
        self.assertIn("not found", flora_failures(None)[0])


if __name__ == "__main__":
    unittest.main()

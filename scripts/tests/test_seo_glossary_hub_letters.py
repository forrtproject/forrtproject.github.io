import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seo_checks import glossary_hub_letters  # noqa: E402
from seo_checks._site import Site  # noqa: E402


class GlossaryHubLettersCheck(unittest.TestCase):
    def test_repeated_cyrillic_letter_fails(self):
        hub = '<nav class=glossary-letters aria-label=x><a href=#letter-n0>О</a><a href=#letter-n1>А</a><a href=#letter-n2>О</a></nav>'
        self.assertEqual(glossary_hub_letters.glossary_letter_failures("glossary/bulgarian/index.html", hub),
                         ["glossary/bulgarian/index.html (letter О listed more than once)"])

    def test_unique_letters_and_non_hubs_pass(self):
        hub = '<nav class="glossary-letters"><a href="#letter-a">A</a><a href="#letter-b">B</a></nav>'
        self.assertEqual(glossary_hub_letters.glossary_letter_failures("glossary/english/index.html", hub), [])
        self.assertEqual(glossary_hub_letters.glossary_letter_failures("glossary/english/x/index.html", "<p>A A</p>"), [])

    def test_build_without_hubs_fails(self):
        with tempfile.TemporaryDirectory() as root:
            self.assertEqual(glossary_hub_letters.check(Site(root, [])),
                             ["glossary/*/index.html (no glossary hub with letters found)"])


if __name__ == "__main__":
    unittest.main()

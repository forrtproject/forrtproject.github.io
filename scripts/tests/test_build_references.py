"""Run with python3 -m unittest discover -s scripts/tests -p test_build_references.py."""
import importlib.util
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

PATH = Path(__file__).resolve().parents[2] / "content" / "glossary" / "_build_references.py"
spec = importlib.util.spec_from_file_location("build_references", PATH)
refs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(refs)


class WorkKey(unittest.TestCase):
    def test_renderings_of_one_work_share_a_key(self):
        older = "Wagge, J. R., Baciu, C., & others. (2019). A demonstration of the Collaborative Replication. <i>Collabra</i>. https://doi.org/10.1525/collabra.177"
        newer = "Wagge, J. R., Baciu, C., et al. (2019). A demonstration of the Collaborative Replication. <i>Collabra</i>. https://doi.org/10.1525/collabra.177"
        moved = "Suber, P. (2015). Open Access Overview. http://legacy.earlham.edu/~peters/fos/overview.htm"
        archived = "Suber, P. (2015). Open Access Overview. https://web.archive.org/web/2026/https://legacy.earlham.edu/"
        self.assertEqual(refs.work_key(older), refs.work_key(newer))
        self.assertEqual(refs.work_key(moved), refs.work_key(archived))

    def test_different_works_stay_apart(self):
        # Two works the central bibliography gives the same DOI.
        rules = "Tennant, J., Bielczyk, N. Z., Cheplygina, V. (2019). Ten simple rules for researchers collaborating on MOOPs. https://doi.org/10.31222/osf.io/et8ak"
        intro = "Tennant, J., Bielczyk, N. Z., Masuzzo, P. (2019). Introducing Massively Open Online Papers (MOOPs). https://doi.org/10.31222/osf.io/et8ak"
        self.assertNotEqual(refs.work_key(rules), refs.work_key(intro))
        self.assertNotEqual(refs.work_key("[https://osf.io/](https://osf.io/)"),
                            refs.work_key("[https://cos.io/](https://cos.io/)"))


class Collect(unittest.TestCase):
    """A Doc fix shows on the reference list before the term files are regenerated."""

    STALE = "Nichols, T. E., Das, S., & others. (2017). Best practices in data analysis and sharing. <i>Nature Neuroscience</i>."
    OLDER = "Nichols, T. E., Das, S., et al. (2017). Best practices in data analysis and sharing. <i>Nature Neuroscience</i>."
    FIXED = "Nichols, T. E., Das, S., Eickhoff, S. B., & Yeo, B. T. T. (2017). Best practices in data analysis and sharing. <i>Nature Neuroscience</i>."

    def collect(self, terms, current):
        with tempfile.TemporaryDirectory() as tmp:
            for language, slug, references in terms:
                os.makedirs(os.path.join(tmp, language), exist_ok=True)
                with open(os.path.join(tmp, language, slug + ".md"), "w", encoding="utf-8") as f:
                    json.dump({"title": slug, "references": references}, f)
            with mock.patch.object(refs, "script_dir", tmp):
                return refs.collect(current)

    def test_current_rendering_replaces_stale_ones(self):
        cited_by = self.collect(
            [("english", "a", [self.STALE]), ("german", "a", [self.STALE]), ("bulgarian", "b", [self.OLDER])],
            [self.FIXED],
        )
        self.assertEqual(list(cited_by), [self.FIXED])
        self.assertEqual(set(cited_by[self.FIXED]), {"english", "german", "bulgarian"})

    def test_ambiguous_current_rendering_is_not_used(self):
        other = self.FIXED.replace("Yeo, B. T. T.", "White, T.")
        cited_by = self.collect([("english", "a", [self.STALE])], [self.FIXED, other])
        self.assertEqual(list(cited_by), [self.STALE])

    def test_identical_renderings_from_two_keys_count_once(self):
        cited_by = self.collect([("english", "a", [self.STALE])], [self.FIXED, self.FIXED])
        self.assertEqual(list(cited_by), [self.FIXED])

    def test_different_work_with_same_title_opening_is_not_used(self):
        # Same first author, year and first 40 title characters, different paper.
        cited = "Smith, J. (2024). Effects of open science policies on research transparency. <i>J</i>."
        other = "Smith, J., & Lee, K. (2024). Effects of open science policies on research reproducibility. <i>J</i>."
        self.assertEqual(refs.work_key(cited), refs.work_key(other))
        cited_by = self.collect([("english", "a", [cited])], [other])
        self.assertEqual(list(cited_by), [cited])


if __name__ == "__main__":
    unittest.main()

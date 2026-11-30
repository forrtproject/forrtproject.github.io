"""Tests for scripts/build_community_map.py (pure logic and mocked I/O, no network)."""

from datetime import date
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build_community_map as cm  # noqa: E402


class OrcidNormalisationTests(unittest.TestCase):
    def test_valid_bare_and_url_orcids(self):
        self.assertEqual(cm.normalise_orcid("0000-0001-9000-8513"), "0000-0001-9000-8513")
        self.assertEqual(
            cm.normalise_orcid("https://orcid.org/0000-0001-7115-956x"),
            "0000-0001-7115-956X",
        )

    def test_repairs_dropped_leading_zero_and_missing_hyphens_when_checksum_valid(self):
        self.assertEqual(cm.normalise_orcid("000-0002-3734-8006"), "0000-0002-3734-8006")
        self.assertEqual(cm.normalise_orcid("0000000190008513"), "0000-0001-9000-8513")

    def test_rejects_org_orcid_bad_checksum_and_placeholders(self):
        self.assertIsNone(cm.normalise_orcid(cm.FORRT_ORG_ORCID))
        self.assertIsNone(cm.normalise_orcid(f"https://orcid.org/{cm.FORRT_ORG_ORCID}"))
        self.assertIsNone(cm.normalise_orcid("0000-0001-9000-8514"))  # bad check digit
        self.assertIsNone(cm.normalise_orcid("0000-315648865"))
        self.assertIsNone(cm.normalise_orcid("-"))
        self.assertIsNone(cm.normalise_orcid(""))
        self.assertIsNone(cm.normalise_orcid(None))


class CityAndCountryCanonicalisationTests(unittest.TestCase):
    def test_country_and_city_normalisation(self):
        self.assertEqual(cm.canonical_country("NL", "The Netherlands"), "Netherlands")
        self.assertEqual(cm.canonical_country("GB", None), "United Kingdom")
        self.assertEqual(cm.canonical_city("Greater London", "GB"), "London")
        self.assertEqual(cm.canonical_city("Fuzhou City", "CN", raw_input="Fuzhou"), "Fuzhou")
        self.assertEqual(cm.canonical_city("Mexico City", "MX", raw_input="Mexico City"), "Mexico City")

    def test_valid_city_string_rejects_state_codes_and_placeholders(self):
        self.assertFalse(cm.valid_city_string("ON", "CA"))
        self.assertFalse(cm.valid_city_string("NC", "US"))
        self.assertFalse(cm.valid_city_string("N/A", "GB"))
        self.assertFalse(cm.valid_city_string("Unknown City", "GB"))
        self.assertTrue(cm.valid_city_string("London", "GB"))
        self.assertTrue(cm.valid_city_string("San Ramón", "CR"))


class AffiliationSelectionTests(unittest.TestCase):
    def test_future_end_date_counts_as_current(self):
        rec = {
            "employments": [
                {"org": "Old Lab", "city": "Boston", "country": "US", "start": "2018-01-01", "end": "2022-06-01", "dis_src": "", "dis_id": ""},
            ],
            "educations": [
                {"org": "ENS", "city": "Paris", "country": "FR", "start": "2025-09-01", "end": "2029-06-30", "dis_src": "ROR", "dis_id": "https://ror.org/05a0dhs15"},
            ],
            "addresses": [],
        }
        entry, kind = cm.pick_best_orcid_entry(rec, None, today="2026-11-30")
        self.assertEqual(kind, "orcid_current_education")
        self.assertEqual(entry["city"], "Paris")

    def test_current_employment_prefers_latest_start_then_openalex_tiebreaker(self):
        rec = {
            "employments": [
                {"org": "Ruhr-Universität Bochum", "city": "Bochum", "country": "DE", "start": None, "end": None, "dis_src": "ROR", "dis_id": "https://ror.org/04tsk2644"},
                {"org": "University of Bern", "city": "Bern", "country": "CH", "start": None, "end": None, "dis_src": "ROR", "dis_id": "https://ror.org/02k7v4d05"},
            ],
            "educations": [],
            "addresses": [],
        }
        oa = {
            "last_known_institutions": [
                {"id": "https://openalex.org/I118564535", "ror": "https://ror.org/02k7v4d05", "country_code": "CH"}
            ]
        }
        entry, kind = cm.pick_best_orcid_entry(rec, oa, today="2026-11-30")
        self.assertEqual(kind, "orcid_current_employment")
        self.assertEqual(entry["city"], "Bern")

    def test_openalex_prefers_orcid_country_hint_and_multiyear_affiliation(self):
        oa = cm.merge_openalex_authors([
            {
                "works_count": 30,
                "last_known_institutions": [
                    {"id": "I1", "ror": "https://ror.org/1", "country_code": "ES"},
                    {"id": "I2", "ror": "https://ror.org/2", "country_code": "AU"},
                ],
                "affiliations": [
                    {"institution": {"id": "I1", "ror": "https://ror.org/1", "country_code": "ES"}, "years": [2026]},
                    {"institution": {"id": "I2", "ror": "https://ror.org/2", "country_code": "AU"}, "years": [2026, 2025, 2024]},
                ],
            }
        ])
        best_with_hint, yr = cm.pick_best_openalex_institution(oa, preferred_countries=["AU"])
        self.assertEqual(best_with_hint["id"], "I2")
        self.assertEqual(yr, 2026)

        best_without_hint, _ = cm.pick_best_openalex_institution(oa, preferred_countries=[])
        self.assertEqual(best_without_hint["id"], "I2")  # multi-year tiebreaker beats single-year 2026


class CollectAndBuildPayloadTests(unittest.TestCase):
    def test_collect_contributors_deduplicates_and_uses_sheet_snapshot_offline(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            csv_path = root / "contributors_cache.csv"
            csv_path.write_text(
                "First name,Middle name,Surname,ORCID iD,Project Name\n"
                "FORRT,,FORRT,0000-0002-7562-5342,Glossary\n"
                "Flavio,,Azevedo,0000-0001-9000-8513,Glossary\n"
                "Flavio,,Azevedo,https://orcid.org/0000-0001-9000-8513,AWoP\n"
                "Jane,,Doe,,Glossary\n"
                "Alice,,Smith,,AWoP\n",
                encoding="utf-8",
            )
            authors_dir = root / "authors"
            (authors_dir / "henrik").mkdir(parents=True)
            (authors_dir / "henrik" / "_index.md").write_text(
                'name: "Henrik Test"\nsocial:\n- link: https://orcid.org/0000-0002-0540-3998\n',
                encoding="utf-8",
            )
            snapshots = {
                "extra_roles": {
                    "orcids": ["0000-0001-7544-2311"],
                    "matched_names": ["jane doe"],
                    "unmatched_names": [],
                }
            }
            contribs, updated = cm.collect_contributors(
                csv_path, authors_dir, offline=True, sheet_snapshots=snapshots
            )
            self.assertFalse(updated)
            self.assertEqual(
                contribs["orcids"],
                ["0000-0001-7544-2311", "0000-0001-9000-8513", "0000-0002-0540-3998"],
            )
            # Jane Doe matched via extra_roles snapshot; only Alice Smith remains without ORCID.
            self.assertEqual(contribs["contributors_with_orcid"], 3)
            self.assertEqual(contribs["contributors_without_orcid"], 1)
            self.assertEqual(contribs["total_contributors"], 4)

    def test_build_map_payload_disambiguates_cities_and_tracks_country_only(self):
        contributors = {
            "orcids": ["O1", "O2", "O3", "O4", "O5"],
            "contributors_with_orcid": 5,
            "contributors_without_orcid": 1,
            "total_contributors": 6,
        }
        cache = {
            "orcids": {
                "O1": {"status": "city", "source": "orcid_current_employment", "city": "London", "country": "United Kingdom", "country_code": "GB", "lat": 51.50853, "lon": -0.12574},
                "O2": {"status": "city", "source": "orcid_current_employment", "city": "Greater London", "country": "United Kingdom", "country_code": "GB", "lat": 51.50745, "lon": -0.12777},
                "O3": {"status": "city", "source": "openalex", "city": "London", "country": "Canada", "country_code": "CA", "lat": 42.98339, "lon": -81.23304},
                "O4": {"status": "country_only", "source": "orcid_address", "country": "Australia", "country_code": "AU"},
                "O5": {"status": "unresolved", "source": "none"},
            }
        }
        payload = cm.build_map_payload(contributors, cache, today="2026-11-30")
        self.assertEqual(len(payload["cities"]), 2)
        self.assertEqual(payload["cities"][0]["label"], "London, United Kingdom")
        self.assertEqual(payload["cities"][0]["count"], 2)
        self.assertEqual(payload["cities"][1]["label"], "London, Canada")
        self.assertEqual(payload["cities"][1]["count"], 1)
        self.assertEqual(payload["country_only"], [{"country": "Australia", "country_code": "AU", "count": 1}])
        s = payload["summary"]
        self.assertEqual(s["mapped_contributors"], 3)
        self.assertEqual(s["country_only_contributors"], 1)
        self.assertEqual(s["unresolved_orcid_contributors"], 1)
        self.assertEqual(s["countries"], 3)  # GB, CA, AU
        self.assertEqual(s["continents"], 3)  # EU, NA, OC
        self.assertEqual(s["coverage_pct"], 50)
        self.assertEqual(s["orcid_coverage_pct"], 60)
        self.assertEqual(s["sources"], {"orcid_current": 2, "openalex": 1, "orcid_past": 0})

    def test_is_fresh_and_empty_output_preserves_existing_file(self):
        cutoff = date(2026, 9, 1)
        self.assertTrue(cm.is_fresh({"checked": "2026-11-30", "status": "city"}, cutoff))
        self.assertFalse(cm.is_fresh({"checked": "2026-11-30", "status": "error"}, cutoff))
        self.assertFalse(cm.is_fresh({"checked": "2026-01-01", "status": "city"}, cutoff))

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            out = root / "community_map.json"
            existing = '{"keep": true}\n'
            out.write_text(existing, encoding="utf-8")
            csv_path = root / "empty.csv"
            csv_path.write_text("First name,Surname,ORCID iD\n", encoding="utf-8")
            code = cm.main([
                "--offline",
                "--output", str(out),
                "--cache", str(root / "cache.json"),
                "--contributors-cache", str(csv_path),
                "--authors-dir", str(root / "no_authors"),
            ])
            self.assertEqual(code, 1)
            self.assertEqual(out.read_text(encoding="utf-8"), existing)

    def test_refresh_preserves_prior_cache_when_orcid_api_errors(self):
        cache = {
            "version": 1,
            "orcids": {
                "0000-0001-9000-8513": {
                    "checked": "2025-01-01",
                    "status": "city",
                    "source": "orcid_current_employment",
                    "city": "Utrecht",
                    "country": "Netherlands",
                    "country_code": "NL",
                    "lat": 52.09083,
                    "lon": 5.12222,
                }
            },
            "geo": {"ror": {}, "grid": {}, "fundref": {}, "aff": {}, "city": {}},
        }
        with patch.object(cm, "fetch_openalex_authors_batch", return_value=({}, True)), \
             patch.object(cm, "fetch_one_orcid", return_value=("0000-0001-9000-8513", None, "error")):
            updated = cm.refresh_stale_orcids(
                ["0000-0001-9000-8513"],
                cache,
                today="2026-11-30",
                cutoff=date(2026, 9, 1),
                refresh_all=False,
                workers=1,
            )
        self.assertEqual(updated, 0)
        self.assertEqual(cache["orcids"]["0000-0001-9000-8513"]["city"], "Utrecht")


if __name__ == "__main__":
    unittest.main()

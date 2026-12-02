"""Tests for scripts/build_nowherelab_map.py (pure logic and mocked I/O, no network)."""

import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build_nowherelab_map as nlm  # noqa: E402


SAMPLE_CSV = """Where in the world are you based?,Count,LAT,LON
India,23,22.52768,78.74062
Brazil,2,-11.9983,-49.5306
,,,
Türkiye,3,38.9598,34.925
"""


class ParseTests(unittest.TestCase):
    def test_parses_country_counts_sorted_and_rounded(self):
        result = nlm.parse(SAMPLE_CSV)
        self.assertEqual(
            result,
            [
                {"country": "Brazil", "count": 2, "lat": -11.9983, "lon": -49.5306},
                {"country": "India", "count": 23, "lat": 22.5277, "lon": 78.7406},
                {"country": "Türkiye", "count": 3, "lat": 38.9598, "lon": 34.925},
            ],
        )

    def test_rejects_fractional_counts(self):
        csv_text = "Header,Count,LAT,LON\nGermany,6.5,51.18,9.69\n"
        with self.assertRaises(ValueError):
            nlm.parse(csv_text)

    def test_rejects_non_positive_counts_and_out_of_range_coords(self):
        for bad in (
            "H,C,LAT,LON\nGermany,0,51.18,9.69\n",
            "H,C,LAT,LON\nGermany,-2,51.18,9.69\n",
            "H,C,LAT,LON\nGermany,2,95.0,9.69\n",
            "H,C,LAT,LON\nGermany,2,51.18,185.0\n",
        ):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    nlm.parse(bad)

    def test_rejects_missing_columns_and_empty_sheet(self):
        with self.assertRaises(ValueError):
            nlm.parse("H,C,LAT,LON\nGermany,6,51.18\n")
        with self.assertRaises(ValueError):
            nlm.parse("H,C,LAT,LON\n,,,\n")


class MainTests(unittest.TestCase):
    def test_keeps_existing_file_and_exits_nonzero_on_fetch_failure(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "nowherelab_members.json"
            original = '[{"country":"Germany","count":6,"lat":51.18,"lon":9.69}]\n'
            out.write_text(original, encoding="utf-8")
            with patch.object(nlm, "OUTPUT_PATH", str(out)), patch.object(
                nlm.urllib.request, "urlopen", side_effect=OSError("offline")
            ):
                rc = nlm.main()
            self.assertEqual(rc, 1)
            self.assertEqual(out.read_text(encoding="utf-8"), original)

    def test_writes_json_and_exits_zero_on_success(self):
        class FakeResponse(io.BytesIO):
            def __enter__(self):
                return self

            def __exit__(self, *args):
                return False

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "nowherelab_members.json"
            with patch.object(nlm, "OUTPUT_PATH", str(out)), patch.object(
                nlm.urllib.request, "urlopen", return_value=FakeResponse(SAMPLE_CSV.encode("utf-8"))
            ):
                rc = nlm.main()
            self.assertEqual(rc, 0)
            written = json.loads(out.read_text(encoding="utf-8"))
            self.assertEqual(len(written), 3)
            self.assertEqual(sum(m["count"] for m in written), 28)


if __name__ == "__main__":
    unittest.main()

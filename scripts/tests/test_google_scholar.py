"""Tests for scripts/gs-cite/google_scholar.py: SerpAPI errors keep the previous citation data."""
import importlib.util
import json
import os
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest import mock

SCRIPT = Path(__file__).resolve().parents[1] / "gs-cite" / "google_scholar.py"
spec = importlib.util.spec_from_file_location("google_scholar", SCRIPT)
google_scholar = importlib.util.module_from_spec(spec)
spec.loader.exec_module(google_scholar)

# The response SerpAPI gave with HTTP 429 on 8 December 2026.
QUOTA_ERROR = {"error": "Your account has run out of searches."}

PROFILE = {
    "cited_by": {
        "table": [
            {"citations": {"all": 1100, "since_2021": 1000}},
            {"h_index": {"all": 14, "since_2021": 13}},
            {"i10_index": {"all": 16, "since_2021": 15}},
        ],
        "graph": [{"year": 2025, "citations": 300}, {"year": 2026, "citations": 350}],
    }
}


class ParseCitationsTest(unittest.TestCase):
    def test_reads_the_summary_and_yearly_counts(self):
        self.assertEqual(
            google_scholar.parse_citations(PROFILE),
            {
                "total_citations": 1100,
                "h_index": 14,
                "i10_index": 16,
                "years": [{"year": 2025, "citations": 300}, {"year": 2026, "citations": 350}],
            },
        )

    def test_reports_serpapi_error_message(self):
        with self.assertRaisesRegex(google_scholar.ScholarError, "run out of searches"):
            google_scholar.parse_citations(QUOTA_ERROR)

    def test_reports_missing_cited_by(self):
        with self.assertRaisesRegex(google_scholar.ScholarError, "cited_by"):
            google_scholar.parse_citations({"author": {"name": "FORRT"}})


class MainTest(unittest.TestCase):
    def test_error_response_fails_and_keeps_previous_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            json_path = os.path.join(tmp, "scholar_citations.json")
            previous = '{"updated": "2026-11-17", "total_citations": 1044}'
            Path(json_path).write_text(previous)
            with mock.patch.dict(os.environ, {"SERPAPI": "test-key"}), \
                    mock.patch.object(google_scholar, "JSON_PATH", json_path), \
                    mock.patch.object(google_scholar, "fetch_profile", return_value=QUOTA_ERROR), \
                    mock.patch.object(google_scholar, "write_chart") as write_chart, \
                    redirect_stdout(StringIO()) as out:
                status = google_scholar.main()
            self.assertEqual(status, 1)
            self.assertEqual(Path(json_path).read_text(), previous)
            write_chart.assert_not_called()
            self.assertIn("::error::", out.getvalue())
            self.assertIn("Your account has run out of searches", out.getvalue())
            self.assertNotIn("test-key", out.getvalue())

    def test_good_response_writes_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            json_path = os.path.join(tmp, "scholar_citations.json")
            with mock.patch.dict(os.environ, {"SERPAPI": "test-key"}), \
                    mock.patch.object(google_scholar, "JSON_PATH", json_path), \
                    mock.patch.object(google_scholar, "fetch_profile", return_value=PROFILE), \
                    mock.patch.object(google_scholar, "write_chart") as write_chart, \
                    redirect_stdout(StringIO()):
                status = google_scholar.main()
            write_chart.assert_called_once()
            self.assertEqual(status, 0)
            data = json.loads(Path(json_path).read_text())
            self.assertEqual(data["total_citations"], 1100)
            self.assertEqual(data["years"][-1], {"year": 2026, "citations": 350})


if __name__ == "__main__":
    unittest.main()

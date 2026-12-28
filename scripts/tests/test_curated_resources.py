"""Exercise bulk validation with small offline sheet exports."""
import csv
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from curated_resources import prepare as bulk


class BulkTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.batch, self.source, self.out = [Path(tmp.name, f) for f in ("batch", "source", "out")]
        with bulk.TEMPLATE.open() as f:
            self.fields = next(csv.reader(f))
        self.row = dict.fromkeys(self.fields, "Example")
        self.row.update(URL="https://example.org/course?a=1", DOI="https://doi.org/10.1234/ABC")
        self.headers = ["Exclude", "Timestamp", "URL/DOI (instructions)", "FORRT_Clusters_New",
                        "Approved", *(f for f in self.fields if f != "URL")]
        self.write(self.source, self.headers, [
            {"URL/DOI (instructions)": "https://doi.org/10.1234/Other", "Exclude": "TRUE"},
            {"URL/DOI (instructions)": "http://EXAMPLE.org/course/?a=2", "DOI": "10.1234/third"},
        ])

    def write(self, file, headers, rows):
        with file.open("w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=headers)
            writer.writeheader()
            writer.writerows(rows)

    def run_batch(self, *rows):
        self.write(self.batch, self.fields, rows)
        bulk.prepare(self.batch, self.source, self.out)

    def test_sheet_order_links_and_approval(self):
        self.run_batch(self.row, dict(self.row, URL="", DOI="doi:10.1234/DEF"))
        with self.out.open() as f:
            reader = csv.DictReader(f)
            first, second = reader
            self.assertEqual(reader.fieldnames, self.headers)
        self.assertEqual(first["URL/DOI (instructions)"], self.row["URL"])
        self.assertEqual(first["DOI"], "10.1234/abc")
        self.assertEqual(second["URL/DOI (instructions)"], "https://doi.org/10.1234/def")
        self.assertTrue(first["Timestamp"])
        self.assertEqual(first["Approved"], "")
        self.assertEqual(first["Exclude"], "")

    def test_matches_in_either_field_and_within_batch(self):
        for change, reason in [
            (dict(DOI="10.1234/other"), "DOI matches source row 2"),
            (dict(URL="https://example.org/course?a=2#part", DOI=""), "URL matches source row 3"),
            (dict(URL="10.1234/THIRD", DOI=""), "DOI matches source row 3"),
            (dict(DOI=""), "URL matches batch row 2"),
            (dict(URL=""), "DOI matches batch row 2"),
        ]:
            with self.subTest(change=change), self.assertRaisesRegex(ValueError, reason):
                self.run_batch(self.row, dict(self.row, **change))
            self.assertFalse(self.out.exists())

    def test_invalid_batch_never_writes_partial_output(self):
        for change in [dict(Abstract=" "), dict(URL="", DOI=""), dict(DOI="n/a"),
                       dict(URL="https://doi.org/10.1234/xyz"), dict(URL="example.org"),
                       dict(Title="=1+1")]:
            with self.subTest(change=change), self.assertRaisesRegex(ValueError, "batch row 3"):
                self.run_batch(dict(self.row, URL="https://example.org/separate", DOI=""),
                               dict(self.row, **change))
            self.assertFalse(self.out.exists())

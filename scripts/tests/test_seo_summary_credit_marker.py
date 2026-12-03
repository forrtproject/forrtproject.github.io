import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seo_checks import summary_credit_marker  # noqa: E402
from seo_checks._site import Site  # noqa: E402


class SummaryCreditMarkerCheck(unittest.TestCase):
    credit = '<p class="summary-credit"><small>Summary by Dr Tamara Kalandadze</small></p>'
    marked = {"summary_1": {"Title": "Paper ⬦"}, "summary_2": {"Title": "Other paper ⌺⬦"}}

    def check(self, html, *, dei_html="", summaries=None, missing=None):
        with tempfile.TemporaryDirectory() as public:
            for slug, body in (("", ""), ("open-reproducible", html), ("diversity-equity-inclusion", dei_html)):
                if slug == missing:
                    continue
                collection = Path(public) / "summaries" / slug / "index.html"
                collection.parent.mkdir(parents=True, exist_ok=True)
                collection.write_text(body, encoding="utf-8")
            return summary_credit_marker.credit_failures(public, summaries or {})

    def test_title_markers_fail_in_html_and_json_ld(self):
        for html in ("<h3>Paper ⬦</h3>", "<h3>Paper &#x2b26;</h3>",
                     r'<script type="application/ld+json">{"name":"Paper \u2b26"}</script>'):
            with self.subTest(html=html):
                self.assertEqual(self.check(html), ["summaries/open-reproducible/index.html: raw summary author marker"])

    def test_missing_page_fails(self):
        self.assertEqual(self.check("", missing="diversity-equity-inclusion"),
                         ["summaries/diversity-equity-inclusion/index.html: missing page"])

    def test_no_credit_needed_for_data_without_author_markers(self):
        self.assertEqual(self.check("<h3>Paper ◈ ⌺</h3>", summaries={"summary_1": {"Title": "Paper ◈ ⌺"}}), [])
        self.assertTrue(self.check(self.credit))

    def test_requires_credits_matching_each_collections_data(self):
        self.assertEqual(self.check(self.credit * 2, dei_html=self.credit, summaries=self.marked), [])
        failures = self.check(self.credit, dei_html=self.credit.replace("Tamara", "Other"), summaries=self.marked)
        self.assertEqual(failures, [
            "summaries/open-reproducible/index.html: expected 2 written credits, found 1 matching out of 1 credit lines",
            "summaries/diversity-equity-inclusion/index.html: expected 1 written credits, found 0 matching out of 1 credit lines",
        ])

    def test_minified_credit_followed_by_heading(self):
        html = self.credit.replace('class="summary-credit"', 'class=summary-credit').removesuffix("</p>")
        self.assertEqual(self.check(html + "<h4>Main takeaways</h4>", summaries={"summary_1": {"Title": "Paper ⬦"}}), [])

    def test_check_reads_the_builds_data_folder(self):
        with tempfile.TemporaryDirectory() as data, mock.patch.dict(os.environ, {"HUGO_DATADIR": data}):
            self.assertIn("could not read", summary_credit_marker.check(Site(data, []))[0])
            (Path(data) / "summaries.json").write_text(json.dumps(self.marked), encoding="utf-8")
            self.assertEqual([f.rpartition(": ")[2] for f in summary_credit_marker.check(Site(data, []))], ["missing page"] * 3)


if __name__ == "__main__":
    unittest.main()

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seo_checks import earlier_clusters_retired  # noqa: E402
from seo_checks._site import load_site  # noqa: E402


SITEMAP_OK = (
    '<?xml version="1.0" encoding="utf-8"?>'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    '<url><loc>https://forrt.org/clusters/</loc></url>'
    '</urlset>'
)


def _redirect_html(target):
    return (
        f"<!doctype html><html><head>"
        f"<link rel='canonical' href='{target}'>"
        f"<meta http-equiv='refresh' content='0; url={target}'>"
        f"</head><body><a href='{target}'>Continue</a></body></html>"
    )


def _build_site(public, base="https://forrt.org", omit=(), override=None, sitemap=SITEMAP_OK, extra_feeds=()):
    override = override or {}
    for rel, target_path in earlier_clusters_retired.EXPECTED_REDIRECTS.items():
        if rel in omit:
            continue
        html = override.get(rel, _redirect_html(f"{base}{target_path}"))
        dest = Path(public) / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(html, encoding="utf-8")
    for rel in extra_feeds:
        feed = Path(public) / rel
        feed.parent.mkdir(parents=True, exist_ok=True)
        feed.write_text("<rss/>", encoding="utf-8")
    if sitemap is not None:
        (Path(public) / "sitemap.xml").write_text(sitemap, encoding="utf-8")


class EarlierClustersRetiredCheck(unittest.TestCase):
    def test_valid_redirects_pass_on_prod_and_staging(self):
        for base in ("https://forrt.org", "https://staging.forrt.org", "https://staging.forrt.org/preview"):
            with self.subTest(base=base), tempfile.TemporaryDirectory() as public:
                _build_site(public, base=base)
                self.assertEqual(earlier_clusters_retired.check(load_site(public)), [])

    def test_missing_redirect_fails(self):
        with tempfile.TemporaryDirectory() as public:
            _build_site(public, omit=("forrt_clusters/preregistration/index.html",))
            failures = earlier_clusters_retired.check(load_site(public))
            self.assertEqual(failures, ["forrt_clusters/preregistration/index.html (missing redirect stub)"])

    def test_wrong_target_host_or_prefix_fails(self):
        with tempfile.TemporaryDirectory() as public:
            _build_site(
                public,
                override={
                    "forrt_clusters/preregistration/index.html": _redirect_html("https://forrt.org/clusters/cluster-1/"),
                    "forrt_clusters/index.html": _redirect_html("https://evil.example/clusters/"),
                    "forrt_clusters/open-data-and-materials/index.html": _redirect_html("https://forrt.org/sub/clusters/cluster-6/"),
                },
            )
            failures = earlier_clusters_retired.check(load_site(public))
            self.assertEqual(len(failures), 3)
            self.assertTrue(any("forrt_clusters/preregistration/index.html" in f for f in failures))
            self.assertTrue(any("forrt_clusters/index.html" in f for f in failures))
            self.assertTrue(any("forrt_clusters/open-data-and-materials/index.html" in f for f in failures))

    def test_sitemap_entry_or_feed_fails(self):
        bad_sitemap = (
            '<?xml version="1.0" encoding="utf-8"?>'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
            '<url><loc>https://forrt.org/forrt_clusters/</loc></url>'
            '<url><loc>https://staging.forrt.org/preview/FORRT_Clusters/preregistration/</loc></url>'
            '</urlset>'
        )
        with tempfile.TemporaryDirectory() as public:
            _build_site(
                public,
                sitemap=bad_sitemap,
                extra_feeds=("forrt_clusters/index.xml", "forrt_clusters/preregistration/index.xml"),
            )
            failures = earlier_clusters_retired.check(load_site(public))
            self.assertIn("forrt_clusters/index.xml (retired taxonomy feed still generated)", failures)
            self.assertIn("forrt_clusters/preregistration/index.xml (retired taxonomy feed still generated)", failures)
            self.assertIn("sitemap.xml (lists retired path /forrt_clusters/)", failures)
            self.assertIn("sitemap.xml (lists retired path /preview/FORRT_Clusters/preregistration/)", failures)


if __name__ == "__main__":
    unittest.main()

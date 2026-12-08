import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seo_checks import cluster_sidebar_counts  # noqa: E402
from seo_checks._site import Site  # noqa: E402

DOT = '<span class="lp-dot" role="img" title="Has teaching materials" aria-label="Has teaching materials"></span>'


class ClusterSidebarCountsCheck(unittest.TestCase):
    def failures(self, badge):
        with tempfile.TemporaryDirectory() as public:
            page = Path(public) / "clusters" / "cluster-1" / "index.html"
            page.parent.mkdir(parents=True)
            page.write_text('<ul class="cluster-nav-subs"><li><a><span>History</span>%s</a></li></ul>' % badge,
                            encoding="utf-8")
            return cluster_sidebar_counts.check(Site(public, []))

    def test_dot_only_or_no_badge_passes(self):
        self.assertEqual(self.failures('<span class="badge badge-pill">%s</span>' % DOT), [])
        self.assertEqual(self.failures(""), [])

    def test_counted_badge_fails(self):
        for badge in ('<span class="badge badge-pill">27</span>', '<span class="badge badge-pill">%s27</span>' % DOT):
            self.assertEqual(self.failures(badge), ["clusters/cluster-1/index.html"], badge)


if __name__ == "__main__":
    unittest.main()

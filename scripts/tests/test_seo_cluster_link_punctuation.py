import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seo_checks import cluster_link_punctuation  # noqa: E402
from seo_checks._site import Site  # noqa: E402


class ClusterLinkPunctuationCheck(unittest.TestCase):
    def test_trailing_sentence_punctuation_in_cluster_href_fails(self):
        with tempfile.TemporaryDirectory() as public:
            cluster = Path(public) / "clusters" / "cluster-1"
            cluster.mkdir(parents=True)
            (cluster / "index.html").write_text(
                '<div class="fc-summary">'
                '<a href="https://example.org/article.">a</a> '
                '<a href="https://example.org/paren)">b</a> '
                '<a href="https://example.org/bracket]">c</a>'
                '</div>',
                encoding="utf-8",
            )
            failures = cluster_link_punctuation.check(Site(public, []))
            self.assertEqual(
                failures,
                ["clusters/cluster-1/index.html (https://example.org/article., https://example.org/bracket], https://example.org/paren))"],
            )

    def test_clean_and_balanced_cluster_href_passes(self):
        with tempfile.TemporaryDirectory() as public:
            cluster = Path(public) / "clusters" / "cluster-1"
            cluster.mkdir(parents=True)
            (cluster / "index.html").write_text(
                '<div class="fc-summary">'
                'See <a href="https://example.org/article">https://example.org/article</a>. '
                'And <a href="https://en.wikipedia.org/wiki/Open_science_(movement)">wiki</a>.'
                '</div>',
                encoding="utf-8",
            )
            self.assertEqual(cluster_link_punctuation.check(Site(public, [])), [])


if __name__ == "__main__":
    unittest.main()

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seo_checks import mega_menu_lead  # noqa: E402
from seo_checks._site import Site  # noqa: E402


def run_check(html):
    with tempfile.TemporaryDirectory() as public:
        (Path(public) / "index.html").write_text(html, encoding="utf-8")
        return mega_menu_lead.check(Site(public, []))


class MegaMenuLeadCheck(unittest.TestCase):
    def test_valid_menus_pass(self):
        html = """
        <div class="mega" id="menu-about">
          <div class="mega-top"><a href="/about/us/" class="mega-lead">About FORRT</a></div>
          <div class="mega-inner"><div><p class="mega-title">Who we are</p><a href="/about/mission/">Mission</a></div></div>
        </div>
        <div class="mega" id="menu-replications">
          <div class="mega-top"><a href="/replication-hub/" class="mega-lead">About Replication Hub</a></div>
          <div class="mega-inner">
            <div><a href="/flora-explorer/">FLoRA Explorer</a></div>
            <div>
              <a href="https://ejournals.uni-muenster.de/replicationresearch/mentorshipprogram">R2 Mentorship Program</a>
              <a href="/rjf/">Replication Journal Federation</a>
            </div>
          </div>
        </div>
        """
        self.assertEqual(run_check(html), [])

    def test_forrt_absolute_and_prefixed_paths_pass(self):
        html = """
        <div class="mega" id="menu-replications">
          <div class="mega-top"><a href="/preview/replication-hub/" class="mega-lead">About Replication Hub</a></div>
          <div class="mega-inner">
            <div><a href="https://forrt.org/flora-explorer/">FLoRA Explorer</a></div>
            <div>
              <a href="https://ejournals.uni-muenster.de/replicationresearch/mentorshipprogram">R2 Mentorship Program</a>
              <a href="/preview/rjf/">Replication Journal Federation</a>
            </div>
          </div>
        </div>
        """
        self.assertEqual(run_check(html), [])

    def test_no_mega_menus_fails(self):
        failures = run_check("<header><nav><a href='/'>Home</a></nav></header>")
        self.assertEqual(failures, ["index.html: no .mega menus found"])

    def test_missing_replications_menu_fails(self):
        html = """
        <div class="mega" id="menu-about">
          <div class="mega-top"><a href="/about/us/" class="mega-lead">About FORRT</a></div>
          <div class="mega-inner"><div><a href="/about/mission/">Mission</a></div></div>
        </div>
        """
        failures = run_check(html)
        self.assertIn("index.html: missing menu-replications", failures)

    def test_lead_inside_column_fails(self):
        html = """
        <div class="mega" id="menu-about">
          <div class="mega-inner"><div><a href="/about/us/" class="mega-lead">About FORRT</a></div></div>
        </div>
        <div class="mega" id="menu-replications">
          <div class="mega-top"><a href="/replication-hub/" class="mega-lead">About Replication Hub</a></div>
          <div class="mega-inner">
            <div><a href="/flora-explorer/">FLoRA Explorer</a></div>
            <div>
              <a href="https://ejournals.uni-muenster.de/replicationresearch/mentorshipprogram">R2 Mentorship Program</a>
              <a href="/rjf/">Replication Journal Federation</a>
            </div>
          </div>
        </div>
        """
        failures = run_check(html)
        self.assertTrue(any("inside .mega-inner" in f for f in failures))
        self.assertTrue(any("missing .mega-lead in .mega-top" in f for f in failures))

    def test_top_after_inner_fails(self):
        html = """
        <div class="mega" id="menu-replications">
          <div class="mega-inner">
            <div><a href="/flora-explorer/">FLoRA Explorer</a></div>
            <div>
              <a href="https://ejournals.uni-muenster.de/replicationresearch/mentorshipprogram">R2 Mentorship Program</a>
              <a href="/rjf/">Replication Journal Federation</a>
            </div>
          </div>
          <div class="mega-top"><a href="/replication-hub/" class="mega-lead">About Replication Hub</a></div>
        </div>
        """
        failures = run_check(html)
        self.assertTrue(any("appears after .mega-inner" in f for f in failures))

    def test_wrong_domain_and_missing_rephub_links_fail(self):
        html = """
        <div class="mega" id="menu-replications">
          <div class="mega-top"><a href="/replication-hub/" class="mega-lead">About Replication Hub</a></div>
          <div class="mega-inner">
            <div><a href="https://evil.example/flora-explorer/">FLoRA Explorer</a></div>
            <div><a href="//evil.example/rjf/">Replication Journal Federation</a></div>
          </div>
        </div>
        """
        failures = run_check(html)
        self.assertEqual(len(failures), 3)


if __name__ == "__main__":
    unittest.main()

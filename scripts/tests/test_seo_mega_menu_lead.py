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

    def test_lead_inside_column_fails(self):
        html = """
        <div class="mega" id="menu-about">
          <div class="mega-inner"><div><a href="/about/us/" class="mega-lead">About FORRT</a></div></div>
        </div>
        """
        failures = run_check(html)
        self.assertTrue(any("inside .mega-inner" in f for f in failures))
        self.assertTrue(any("missing .mega-lead in .mega-top" in f for f in failures))

    def test_missing_rephub_links_fail(self):
        html = """
        <div class="mega" id="menu-replications">
          <div class="mega-top"><a href="/replication-hub/" class="mega-lead">About Replication Hub</a></div>
          <div class="mega-inner"><div><a href="/replication-hub/flora/">FLoRA</a></div></div>
        </div>
        """
        failures = run_check(html)
        self.assertEqual(len(failures), 3)


if __name__ == "__main__":
    unittest.main()

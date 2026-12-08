import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seo_checks import reversals_board  # noqa: E402
from seo_checks._site import Site  # noqa: E402


def failures(html):
    """The check on a Reversals page with this HTML (None: no page)."""
    with tempfile.TemporaryDirectory() as public:
        if html is not None:
            page = Path(public) / reversals_board.REVERSALS_PAGE
            page.parent.mkdir(parents=True)
            page.write_text(html, encoding="utf-8")
        return reversals_board.check(Site(public, []))


def board(total, **tiles):
    cells = "".join('<div class="outcome-tile status-%s"><span class="outcome-many">%d</span> '
                    '<span class="outcome-word">%s</span></div>' % (word.replace("_", "-"), many, word)
                    for word, many in tiles.items())
    return ('<section class="outcome-board"><p class="h2" id="outcome-board-title">What replications found for %d '
            'effects</p><div class="outcome-tiles">%s</div></section>' % (total, cells))


def entry(status, close=True):
    rows = '<li>Status: %s</li><li>Original paper: x</li>' % status if status else '<li>Original paper: x</li>'
    if not close:
        rows = rows.replace("</li>", "")
    return ('<li><p><strong>Effect</strong>. Text.\n<details class="spoiler"><summary>Statistics</summary>'
            '<div class="spoiler-body"><ul>%s</ul></div></details>%s' % (rows, "</li>" if close else ""))


FILTER = '<div class="list-filter" hidden></div>'
ENTRIES = "<h2>Social</h2><ul>%s%s%s</ul><h2>Cognitive</h2><ul>%s</ul>" % (
    entry("not replicated"), entry("replicated (but smaller)"), entry("mixed"), entry(""))
# A spoiler outside the lists, lists of links without spoilers and numbered lists are not entries.
EXTRA = ('<details class="spoiler"><summary>About this project</summary><div class="spoiler-body"><ul>'
         '<li>Status: reversed</li></ul></div></details><ul><li><a href="#">Further literature</a></li></ul>'
         '<ol>%s</ol>' % entry("reversed"))  # site.js counts items of <ul> only


class ReversalsBoardCheck(unittest.TestCase):
    def test_matching_totals_pass(self):
        html = board(4, replicated=1, mixed=1, not_replicated=1, no_status=1) + FILTER + ENTRIES + EXTRA
        self.assertEqual(failures(html), [])

    def test_minified_page_without_closing_items_passes(self):
        entries = "<ul>%s%s</ul>" % (entry("reversed", close=False), entry("Mixed results", close=False))
        self.assertEqual(failures(board(2, mixed=1, reversed=1) + FILTER + entries), [])

    def test_wrong_tile_or_title_fails(self):
        result = failures(board(4, replicated=2, mixed=1, not_replicated=1) + FILTER + ENTRIES)
        self.assertEqual(len(result), 1)
        self.assertIn("static tiles", result[0])
        result = failures(board(5, replicated=1, mixed=1, not_replicated=1, no_status=1) + FILTER + ENTRIES)
        self.assertIn("board title", result[0])

    def test_page_without_static_board_fails(self):
        self.assertIn("static tiles {}", failures(FILTER + ENTRIES)[0])

    def test_entries_before_the_filter_or_no_page_fail(self):
        self.assertIn("no effects", failures(board(4, replicated=4) + ENTRIES + FILTER)[0])
        self.assertIn("not found", failures(None)[0])


if __name__ == "__main__":
    unittest.main()

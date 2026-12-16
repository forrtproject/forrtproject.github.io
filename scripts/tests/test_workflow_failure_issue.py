"""Run with python3 -m unittest discover -s scripts/tests -p test_workflow_failure_issue.py."""
import contextlib
import io
import json
from pathlib import Path
import subprocess
import sys
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import create_workflow_failure_issue as report

TITLE = "Data Processing Failure: Curated Resources Processing"


def run_with(list_result):
    """Report a failure with `gh api` answering `list_result`; return the gh issue subcommands run."""
    calls = []

    def fake_run(args, **kwargs):
        calls.append(args)
        if args[1] == 'api':
            return list_result
        return subprocess.CompletedProcess(args, 0, stdout="ok\n", stderr="")

    with mock.patch.object(report.subprocess, 'run', side_effect=fake_run), \
            contextlib.redirect_stdout(io.StringIO()):
        ok = report.create_issue("Curated Resources Processing", "boom", "https://example.org/run/2")
    return ok, [c[1:4] for c in calls if c[1] == 'issue']


def listed(*pages):
    return subprocess.CompletedProcess([], 0, stdout=json.dumps(list(pages)), stderr="")


NEAR = {"number": 5, "title": "Data Processing Failure: Curated Resources Validation"}


class ReportTests(unittest.TestCase):
    def test_comments_on_lowest_exact_title_across_pages(self):
        ok, writes = run_with(listed(
            [NEAR, {"number": 12, "title": TITLE}],
            [{"number": 9, "title": TITLE},
             {"number": 3, "title": TITLE, "pull_request": {}}],
        ))
        self.assertTrue(ok)
        self.assertEqual(writes, [['issue', 'comment', '9']])

    def test_creates_when_only_near_match_is_open(self):
        ok, writes = run_with(listed([NEAR]))
        self.assertTrue(ok)
        self.assertEqual([w[:2] for w in writes], [['issue', 'create']])

    def test_writes_nothing_when_lookup_fails_or_is_invalid(self):
        for result in (subprocess.CompletedProcess([], 1, stdout="", stderr="HTTP 502"),
                       subprocess.CompletedProcess([], 0, stdout='{"message": "Not Found"}', stderr="")):
            with self.subTest(stdout=result.stdout):
                ok, writes = run_with(result)
                self.assertFalse(ok)
                self.assertEqual(writes, [])


if __name__ == '__main__':
    unittest.main()

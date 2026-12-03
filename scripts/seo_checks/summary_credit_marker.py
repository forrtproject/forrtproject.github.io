"""Summaries show written credit without a raw author marker.

Summary pages exist and use the written credits expected from the build's data.
"""

import json
import os
from html import unescape
from html.parser import HTMLParser


class SummaryCreditParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.credits = []
        self.credit = None

    def finish_credit(self):
        if self.credit is not None:
            self.credits.append(" ".join("".join(self.credit).split()))
            self.credit = None

    def handle_starttag(self, tag, attrs):
        if tag in ("p", "h4"):
            # Hugo's minifier can omit </p> before the next paragraph or heading.
            self.finish_credit()
        if tag == "p" and "summary-credit" in (dict(attrs).get("class") or "").split():
            self.credit = []

    def handle_data(self, data):
        if self.credit is not None:
            self.credit.append(data)

    def handle_endtag(self, tag):
        if tag == "p":
            self.finish_credit()

    def close(self):
        super().close()
        self.finish_credit()


def credit_failures(public_dir, summaries):
    marked_titles = [s.get("Title") or "" for s in summaries.values() if "⬦" in (s.get("Title") or "")]
    expected_counts = {
        "summaries/index.html": None,
        "summaries/open-reproducible/index.html": len(marked_titles),
        "summaries/diversity-equity-inclusion/index.html": sum("⌺" in title for title in marked_titles),
    }
    credit_text = "Summary by Dr Tamara Kalandadze"
    failures = []
    for path, expected in expected_counts.items():
        full_path = os.path.join(public_dir, path)
        if not os.path.isfile(full_path):
            failures.append(f"{path}: missing page")
            continue
        with open(full_path, encoding="utf-8", errors="replace") as handle:
            html = handle.read()
        if "⬦" in unescape(html) or r"\u2b26" in html.lower():
            failures.append(f"{path}: raw summary author marker")
        if expected is not None:
            parser = SummaryCreditParser()
            parser.feed(html)
            parser.close()
            if parser.credits != [credit_text] * expected:
                actual = parser.credits.count(credit_text)
                failures.append(f"{path}: expected {expected} written credits, found {actual} "
                                f"matching out of {len(parser.credits)} credit lines")
    return failures


def check(site):
    data_dir = os.environ.get("HUGO_DATADIR", "data")
    path = os.path.join(data_dir, "summaries.json")
    try:
        with open(path, encoding="utf-8") as handle:
            summaries = json.load(handle)
    except (OSError, ValueError) as error:
        return [f"{path}: could not read the build's summaries data ({error})"]
    return credit_failures(site.public_dir, summaries)

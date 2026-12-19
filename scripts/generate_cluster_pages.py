#!/usr/bin/env python3
"""Generate content/clusters/cluster-N/index.md from data/clusters_v4.json (re-run after JSON changes).

The /clusters/ share image is rendered separately: after the clusters change, rebuild the
site and run scripts/render_clusters_share_image.py <build-dir>.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "clusters_v4.json"
# The meta description is the summary in full; Open Graph shortens past 200 characters (site_head.html).
SUMMARY_MAX = 200


def toml_escape(s: str) -> str:
    return s.replace("\\", "\\\\").replace('"', '\\"')


def summarise(desc: str) -> str:
    """The description's leading sentences that fit in SUMMARY_MAX characters; if the first sentence
    is longer, its first clause, else a cut on a word boundary."""
    plain = " ".join(desc.replace("​", "").split())
    if not plain:
        return ""
    out = ""
    for sentence in re.split(r"(?<=[.!?])\s+(?=[A-Z\"“(])", plain):
        joined = f"{out} {sentence}".strip()
        if len(joined) > SUMMARY_MAX:
            break
        out = joined
    if out:
        return out
    clause = plain.split("; ")[0]
    if len(clause) <= SUMMARY_MAX:
        return clause.rstrip(".,;:") + "."
    return plain[:SUMMARY_MAX - 1].rsplit(" ", 1)[0].rstrip(".,;:") + "…"


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    for c in data["clusters"]:
        n = int(c["number"])
        name = c["name"]
        slug = f"cluster-{n}"
        summary = summarise(c.get("description") or "")

        # site_head.html appends "| FORRT" to the title.
        title = f"Cluster {n}: {name}"
        heading = f"Cluster {n}: {name}"

        kws = [
            f"FORRT cluster {n}",
            "open science",
            "reproducible research",
            name,
        ]
        kw_toml = ", ".join(json.dumps(k) for k in kws)

        md = f"""+++
type = "clusters"
layout = "cluster"
cluster_number = {n}
title = "{toml_escape(title)}"
heading_title = "{toml_escape(heading)}"
summary = "{toml_escape(summary)}"

keywords = [ {kw_toml} ]

date = 2024-01-01
draft = false

[sitemap]
  changefreq = "monthly"
  priority = 0.85
+++
"""

        out = ROOT / "content" / "clusters" / slug / "index.md"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(md, encoding="utf-8")
        print("Wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()

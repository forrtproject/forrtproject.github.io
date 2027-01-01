#!/usr/bin/env python3
"""Build static/data/nowherelab_members.json for the Nowhere Lab member map.

Source: the responses to the Nowhere Lab members survey (a Google Form), one
row per member. Only the country column is fetched: NOWHERELAB_COUNTRIES_CSV_URL
holds the sheet's CSV export address limited to that column, and is a repository
secret because the sheet is meant for members. The header row is skipped, so the
question can be reworded freely.

Each country is placed by scripts/nowherelab_countries.csv, which lists every
option of the form's country question. If an option is added or renamed in the
form, add it there too.

Hugo reads the JSON this script writes at build time through
layouts/partials/nowherelab_map_data.html for the SVG map on /nowherelab/.
If the sheet cannot be fetched or fails validation, the existing JSON is kept.

Usage:
    NOWHERELAB_COUNTRIES_CSV_URL=... python3 scripts/build_nowherelab_map.py
"""

from collections import Counter
import csv
import io
import json
import os
import sys
import urllib.request

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_PATH = os.path.join(ROOT_DIR, "static", "data", "nowherelab_members.json")
COUNTRIES_PATH = os.path.join(ROOT_DIR, "scripts", "nowherelab_countries.csv")
URL_VARIABLE = "NOWHERELAB_COUNTRIES_CSV_URL"


def load_coordinates() -> dict[str, tuple[float, float]]:
    with open(COUNTRIES_PATH, encoding="utf-8", newline="") as f:
        return {row["country"]: (float(row["lat"]), float(row["lon"])) for row in csv.DictReader(f)}


def parse(text: str, coordinates: dict[str, tuple[float, float]]) -> list[dict]:
    counts = Counter()
    for i, row in enumerate(csv.reader(io.StringIO(text)), start=1):
        if i == 1 or not row or not row[0].strip():  # the question is optional
            continue
        country = row[0].strip()
        if len(row) > 1 or country not in coordinates:
            # Name the row only: this log is public, and a moved column could hold personal details.
            raise ValueError(f"row {i} is not a single country listed in scripts/nowherelab_countries.csv")
        counts[country] += 1
    if not counts:
        raise ValueError("no member rows found")
    return [
        {"country": c, "count": counts[c], "lat": coordinates[c][0], "lon": coordinates[c][1]}
        for c in sorted(counts)
    ]


def main() -> int:
    try:
        url = os.environ.get(URL_VARIABLE)
        if not url:
            raise ValueError(f"{URL_VARIABLE} is not set")
        req = urllib.request.Request(url, headers={"User-Agent": "FORRT-build/1.0"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            members = parse(resp.read().decode("utf-8"), load_coordinates())
    except Exception as exc:  # keep the committed data; the workflow step continues on error
        print(f"WARNING: Nowhere Lab map data not updated: {exc}")
        return 1
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(members, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(f"Wrote {len(members)} countries, {sum(m['count'] for m in members)} members to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

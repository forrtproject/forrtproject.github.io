"""Update FORRT's Google Scholar citation numbers from SerpAPI.

Source: the Google Scholar author profile JrBcgGMAAAAJ, fetched through SerpAPI's
google_scholar_author engine with the key in the SERPAPI environment variable.

Writes data/scholar_citations.json, which layouts/shortcodes/citation_chart.html draws
on /publications/, and content/publications/citation_chart.webp, the picture that
stays as its fallback.

When SerpAPI returns an error (for example "Your account has run out of searches") or
a response without citation data, the script prints the reason, writes nothing and
exits with status 1. data-processing.yml restores the previous files from
build-resources before this step and opens an issue when it fails.

Usage:
    SERPAPI=<key> python3 scripts/gs-cite/google_scholar.py
"""
import datetime
import json
import os
import sys

AUTHOR_ID = "JrBcgGMAAAAJ"
JSON_PATH = "data/scholar_citations.json"
CHART_PATH = "content/publications/citation_chart.webp"


class ScholarError(Exception):
    """SerpAPI gave no usable citation data."""


def fetch_profile(api_key):
    """Return SerpAPI's JSON response for the author profile."""
    import requests

    try:
        response = requests.get(
            "https://serpapi.com/search.json",
            params={
                "engine": "google_scholar_author",
                "author_id": AUTHOR_ID,
                "hl": "en",
                "api_key": api_key,
                "no_cache": "false",
            },
            timeout=60,
        )
    except requests.RequestException as exc:
        # The exception text can contain the request URL, and with it the key.
        raise ScholarError(f"could not reach SerpAPI ({type(exc).__name__})") from None
    try:
        data = response.json()
    except ValueError:
        raise ScholarError(f"SerpAPI returned HTTP {response.status_code} without JSON") from None
    if not isinstance(data, dict):
        raise ScholarError(f"SerpAPI returned HTTP {response.status_code} with unexpected JSON")
    if "error" not in data and response.status_code != 200:
        data["error"] = f"HTTP {response.status_code}"
    return data


def parse_citations(data):
    """Return the citation summary from a SerpAPI author response, or raise ScholarError."""
    if data.get("error"):
        raise ScholarError(f"SerpAPI error: {data['error']}")
    try:
        table = data["cited_by"]["table"]
        return {
            "total_citations": table[0]["citations"]["all"],
            "h_index": table[1]["h_index"]["all"],
            "i10_index": table[2]["i10_index"]["all"],
            "years": [{"year": item["year"], "citations": item["citations"]} for item in data["cited_by"]["graph"]],
        }
    except (KeyError, IndexError, TypeError) as exc:
        raise ScholarError(f"SerpAPI response has no usable cited_by data (missing {exc!r})") from None


def write_json(summary, path):
    """Write the numbers for the chart that citation_chart.html draws in the site's own type and colours."""
    with open(path, "w") as f:
        json.dump({"updated": datetime.date.today().isoformat(), **summary}, f, indent=2)
    print(f"Citation data saved as {path}")


def write_chart(summary, path):
    """Draw the fallback picture used where the JSON is missing."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    years = [item["year"] for item in summary["years"]]
    citations = [item["citations"] for item in summary["years"]]

    fig, ax = plt.subplots(figsize=(6, 4), facecolor="#fefdf6")
    ax.set_facecolor("#fefdf6")
    bars = ax.bar(years, citations, color="gray")

    # Remove frame and axis labels
    for side in ("top", "right", "left", "bottom"):
        ax.spines[side].set_visible(False)
    ax.set_xticks([])
    ax.set_yticks([])

    # Numbers sit at a fixed height: white inside a bar, gray above a short one
    label_y_position = 10
    for bar, citation, year in zip(bars, citations, years):
        text_color = "white" if label_y_position < bar.get_height() else "gray"
        ax.text(bar.get_x() + bar.get_width() / 2, label_y_position,
                str(citation), ha="center", va="bottom", fontsize=14, color=text_color, fontweight="bold")
        ax.text(bar.get_x() + bar.get_width() / 2, -4,
                str(year), ha="center", va="top", fontsize=14, color="gray")

    title_text = (f"Cited by {summary['total_citations']}.\n"
                  f"h-index: {summary['h_index']} | i10-index: {summary['i10_index']}")
    ax.text(0, 1.1, title_text, fontsize=14, fontweight="bold", ha="left", transform=ax.transAxes)

    plt.savefig(path, format="webp", dpi=300, bbox_inches="tight", facecolor=fig.get_facecolor())
    plt.close()
    print(f"Chart saved as {path}")


def main():
    api_key = os.getenv("SERPAPI")
    if not api_key:
        print("::error::The SERPAPI environment variable is missing; citation data left unchanged.")
        return 1
    try:
        summary = parse_citations(fetch_profile(api_key))
    except ScholarError as exc:
        print(f"::error::Google Scholar citations not updated ({str(exc).rstrip('.')}). Kept the previous {JSON_PATH} and {CHART_PATH}.")
        return 1
    write_json(summary, JSON_PATH)
    write_chart(summary, CHART_PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())

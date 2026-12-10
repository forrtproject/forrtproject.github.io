#!/usr/bin/env python3
"""Check pull-request content rules (WebP images, canonical doi.org links, generated files).

Runs in a single GitHub Actions job (.github/workflows/check_content_rules.yaml)
against the PR git diff — stdlib-only, no GitHub API calls required.

Rules (advisory — flagged in the PR comment/summary without failing the check):
  1. Images: flags added/modified .png/.jpg/.jpeg files and non-URL references
     to them in changed text files, honoring
     scripts/webp_conversion/image_ignore_list.txt. Generated and third-party
     images are left alone.
  2. Publisher URLs with embedded DOIs: flags newly added direct publisher URLs
     containing a DOI (e.g. science.org/doi/10.1126/..., pnas.org/doi/...,
     medrxiv.org/content/10.1101/..., ?doi=10....) in hand-maintained files
     under content/, suggesting https://doi.org/<doi>.
  3. Generated files: flags changed, added, deleted or renamed files that a
     generator rewrites from its source (GENERATED_FILES), naming the source to
     edit and the generator to re-run. A PR that commits fresh generator output
     is expected to trigger it.
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
import urllib.parse
from dataclasses import dataclass
from pathlib import Path

COMMENT_MARKER = "<!-- content-rules-check -->"

IGNORE_LIST_FILE = Path("scripts/webp_conversion/image_ignore_list.txt")
IMAGE_EXTENSIONS = (".png", ".jpg", ".jpeg")
TEXT_EXTENSIONS = (".md", ".html", ".txt", ".toml", ".yaml", ".yml")
IMAGE_REF_RE = re.compile(r"([^\s\"'<>()]+\.(?:png|jpg|jpeg))", re.IGNORECASE)

# Images that come from a generator or a third-party library, so a contributor cannot convert them here.
UNCHECKED_IMAGE_PREFIXES = ("content/post/", "content/contributor-analysis/", "static/lib/")

# Hand-maintained content paths checked for newly added publisher-DOI URLs.
# Generated directories (rebuilt from Google Sheets/Docs) are excluded so
# automated data-sync PRs are not blocked by upstream sheet entries.
CONTENT_DOI_EXTENSIONS = (".md", ".html", ".toml", ".yaml", ".yml", ".json")
GENERATED_CONTENT_PREFIXES = (
    "content/glossary/",
    "content/curated_resources/",
    "content/summaries/",
)

# Files a generator rewrites, with the source to fix instead. A hand edit to one of them is
# lost on the generator's next run (see "Generated content" in AGENTS.md). Patterns match the
# whole path; the first match wins. Hand-maintained neighbours (each folder's _index.md,
# the contributor-analysis .Rmd files, data/lesson_plans.json, data/partners.json, ...) stay
# unmatched. Keep this in step with the generators and data-processing.yml's data artifact.
GLOSSARY_LANGUAGES = "english|arabic|bulgarian|chinese|german|turkish"
GENERATED_FILES = tuple((re.compile(pattern), source) for pattern, source in (
    (rf"content/glossary/(?:{GLOSSARY_LANGUAGES})/(?!_index\.md$)[^/]+\.md"
     r"|content/glossary/(?:_glossaries\.json|missing_references\.txt)",
     "the Glossary Google Sheet, then dispatch `data-processing.yml` with `regenerate_glossary` "
     "(runs `content/glossary/_create_glossaries.py`)"),
    (r"content/glossary/apa_lookup\.json|content/glossary/references/index\.md",
     "the Glossary BibTeX Google Doc for a reference, or the Glossary Google Sheet for the terms "
     "citing it (`bibtex_to_apa/bibtex_to_apa.js` and `content/glossary/_build_references.py` "
     "rebuild these on every `data-processing.yml` run)"),
    (r"content/curated_resources/(?!_index\.md$).+",
     "the FORRT Database Google Sheet (`content/resources/resource.py`)"),
    (r"content/post/[^/]+/.+",
     "the FORRT Announcements Google Sheet (`scripts/create_announcements.R`, run by `create_announcements.yml`)"),
    (r"content/contributors/tenzing\.md|scripts/forrt_contribs/contributors_cache\.csv",
     "the Tenzing contributor sheets (`scripts/forrt_contribs/tenzing.py`)"),
    (r"content/contributor-analysis/(?!.*\.Rmd$).+|static/partials/network-graph\.html",
     "the R Markdown in `content/contributor-analysis/`, rendered by `data-processing.yml` from the Tenzing data"),
    (r"data/community_map\.json|scripts/forrt_contribs/community_map_cache\.json",
     "contributors' ORCID and OpenAlex affiliations (`scripts/build_community_map.py`)"),
    (r"data/scholar_citations\.json|content/publications/citation_chart\.webp",
     "Google Scholar (`scripts/gs-cite/google_scholar.py`)"),
    (r"data/(?:featured_resources|pub_cards|filter_tags)\.json",
     "the Recommendations form responses and the Publications sheet (`scripts/build_featured_data.py`)"),
    (r"data/get_involved_projects\.json",
     "the Get Involved Google Sheet, or its fallback `scripts/get_involved/projects.csv` (`scripts/build_get_involved.py`)"),
    (r"data/open_research_games\.json",
     "the Open Research Games Portal tab of the games Google Sheet (`scripts/build_games_portal.py`)"),
    (r"data/lesson_activities\.json",
     "the Reviewed activities tab of the Table of Activities sheet (`scripts/build_lesson_activities.py`)"),
    (r"data/newsletters\.json|static/newsletters/.+",
     "the newsletters sent through EmailOctopus (`scripts/sync_newsletters.py`)"),
    (r"data/citation_oa\.json",
     "OpenAlex and Unpaywall (`scripts/enrich_citation_oa.py`)"),
    (r"data/ga_data\.json",
     "Google Analytics (`scripts/download_ga_data.py`)"),
    (r"data/summaries\.json",
     "the published FORRT summaries Google Doc (`content/summaries/summaries.py`)"),
    (r"data/clusters_v4\.json",
     "the Clusters Google Doc (`scripts/parse_clusters_to_sheet.py --json-only`)"),
    (r"content/clusters/cluster-\d+/index\.md",
     "the Clusters Google Doc (`scripts/parse_clusters_to_sheet.py --json-only`, then `scripts/generate_cluster_pages.py`)"),
    (r"data/disciplines\.json",
     "the Open Research Across Disciplines Google Sheet (`scripts/parse_disciplines_to_json.py`)"),
    (r"data/disciplines_citation\.json",
     "the disciplines Tenzing sheet (`scripts/build_disciplines_citation.py`)"),
    (r"content/about/steering-committee/index\.md",
     "the steering committee and personal-details sheets (`scripts/generate_sc_profiles.py`)"),
    (r"static/data/fred_citation\.txt",
     "the citation in the FReD-data repository (`scripts/update_fred_citation.py`)"),
    (r"static/data/nowherelab_members\.json",
     "the Nowhere Lab members Google Sheet (`scripts/build_nowherelab_map.py`)"),
    (r"assets/gforms/[^/]+\.json",
     "the live Google Form (`scripts/build_google_forms.py`)"),
    (r"assets/css/icons\.css",
     "the Font Awesome files (`scripts/build_fonts.py --icons`)"),
))
GENERATED_EXAMPLES = 3  # paths listed per source before "and N more"

# Matches URLs in prose/markdown/HTML without stopping at balanced parens.
URL_RE = re.compile(r"https?://[^\s\"'<>`]+", re.IGNORECASE)
PUBLISHER_DOI_PATH_RE = re.compile(
    r"/doi/(?:abs/|full/|pdf/|epdf/|pdfdirect/|citedby/)?(10\.\d{4,9}/[^?#]+)",
    re.IGNORECASE,
)
RXIV_DOI_RE = re.compile(
    r"^(?:www\.)?(?:bio|med)rxiv\.org$",
    re.IGNORECASE,
)
RXIV_PATH_RE = re.compile(r"^/content/(10\.1101/[^?#]+)", re.IGNORECASE)
QUERY_DOI_RE = re.compile(r"(?:^|&)(?:doi)=(10\.\d{4,9}/[^&#]+)", re.IGNORECASE)
PREPRINT_SUFFIX_RE = re.compile(
    r"(?:v\d+)?(?:\.(?:full-text|full(?:\.pdf(?:\+html)?)?|abstract|article-info|article-metrics|supplementary-material))?$",
    re.IGNORECASE,
)
HUNK_RE = re.compile(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,\d+)? @@")

TRAIL_PUNCT = ".,;:!?\"'`"


@dataclass(frozen=True)
class DoiViolation:
    path: str
    line: int
    url: str
    doi: str

    @property
    def replacement(self) -> str:
        return f"https://doi.org/{self.doi}"


def _trim_unbalanced_closers(text: str) -> str:
    """Strip trailing ')' / ']' when they have no matching opener inside text."""
    while text and text[-1] in ")]":
        opener = "(" if text[-1] == ")" else "["
        if text.count(opener) < text.count(text[-1]):
            text = text[:-1]
        else:
            break
    return text


def _clean_url_token(raw: str) -> str:
    """Trim surrounding markdown/sentence punctuation from a matched URL token."""
    url = raw.rstrip(TRAIL_PUNCT)
    url = _trim_unbalanced_closers(url)
    url = url.rstrip(TRAIL_PUNCT)
    return url


def extract_publisher_doi(url: str) -> str | None:
    """Return the embedded DOI if url is a non-doi.org publisher URL, else None."""
    cleaned = _clean_url_token(url)
    try:
        parsed = urllib.parse.urlparse(cleaned)
    except ValueError:
        return None
    host = parsed.netloc.lower()
    if not host:
        return None
    # Canonical DOI resolvers and Wayback snapshots are allowed.
    if host in ("doi.org", "dx.doi.org", "www.doi.org", "web.archive.org"):
        return None

    doi: str | None = None
    m = PUBLISHER_DOI_PATH_RE.search(parsed.path)
    if m:
        doi = m.group(1)
    elif RXIV_DOI_RE.match(host):
        m = RXIV_PATH_RE.match(parsed.path)
        if m:
            doi = PREPRINT_SUFFIX_RE.sub("", m.group(1).rstrip("/"))
    else:
        m = QUERY_DOI_RE.search(parsed.query)
        if m:
            doi = urllib.parse.unquote(m.group(1))

    if not doi:
        return None

    doi = urllib.parse.unquote(doi).rstrip("/")
    doi = _trim_unbalanced_closers(doi).rstrip(TRAIL_PUNCT)
    return doi or None


def is_checked_content_path(rel_path: str) -> bool:
    """True if rel_path is a hand-maintained content file checked for DOI URLs."""
    norm = rel_path.replace("\\", "/")
    if not norm.startswith("content/"):
        return False
    if any(norm.startswith(prefix) for prefix in GENERATED_CONTENT_PREFIXES):
        return False
    return norm.lower().endswith(CONTENT_DOI_EXTENSIONS)


def find_publisher_doi_in_diff(diff_text: str) -> list[DoiViolation]:
    """Scan unified-0 git diff text and return publisher-DOI violations on added lines."""
    violations: list[DoiViolation] = []
    current_file: str | None = None
    in_hunk = False
    line_no = 0
    seen: set[tuple[str, int, str]] = set()

    for raw_line in diff_text.splitlines():
        if raw_line.startswith("diff --git "):
            current_file = None
            in_hunk = False
            line_no = 0
            continue
        if not in_hunk:
            if raw_line.startswith("+++ b/"):
                current_file = raw_line[6:]
                line_no = 0
                continue
            if raw_line.startswith("+++ "):
                current_file = None
                continue
        if raw_line.startswith("@@ "):
            m = HUNK_RE.match(raw_line)
            if m:
                line_no = int(m.group(1))
                in_hunk = True
            continue
        if not in_hunk or not current_file or not is_checked_content_path(current_file):
            continue
        if raw_line.startswith("+"):
            added = raw_line[1:]
            for m in URL_RE.finditer(added):
                url = _clean_url_token(m.group(0))
                doi = extract_publisher_doi(url)
                if doi:
                    key = (current_file, line_no, url)
                    if key not in seen:
                        seen.add(key)
                        violations.append(DoiViolation(current_file, line_no, url, doi))
            line_no += 1

    return violations


def load_ignore_list(path: Path = IGNORE_LIST_FILE) -> set[str]:
    if not path.is_file():
        return set()
    return {
        line.strip()
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.strip().startswith("#")
    }


def check_images(
    changed_files: list[tuple[str, str]],
    repo_root: Path = Path("."),
    ignore_list: set[str] | None = None,
) -> tuple[list[str], list[str]]:
    """Check added/modified files for non-WebP image files and local references."""
    ignored = ignore_list if ignore_list is not None else load_ignore_list(repo_root / IGNORE_LIST_FILE)
    images_found: list[str] = []
    references_found: list[str] = []

    for status, rel_path in changed_files:
        if status not in ("A", "M", "R", "C"):
            continue
        lower = rel_path.lower()
        if lower.endswith(IMAGE_EXTENSIONS):
            if rel_path not in ignored and not rel_path.startswith(UNCHECKED_IMAGE_PREFIXES):
                images_found.append(rel_path)
        elif lower.endswith(TEXT_EXTENSIONS):
            full = repo_root / rel_path
            if not full.is_file():
                continue
            text = full.read_text(encoding="utf-8", errors="ignore")
            for match in IMAGE_REF_RE.findall(text):
                if match in ignored or "http://" in match or "https://" in match:
                    continue
                references_found.append(f"{rel_path}: {match}")

    return images_found, references_found


def git_changed_files(base: str, head: str) -> list[tuple[str, str]]:
    """Return [(status_letter, path)] for files changed between base...head."""
    out = subprocess.check_output(
        ["git", "diff", "--name-status", f"{base}...{head}"],
        text=True,
    )
    results: list[tuple[str, str]] = []
    for line in out.splitlines():
        if not line.strip():
            continue
        parts = line.split("\t")
        status = parts[0][0]
        path = parts[-1]
        results.append((status, path))
    return results


def generated_source(path: str) -> str | None:
    """Return the source to fix instead of path, or None if no generator writes path."""
    for pattern, source in GENERATED_FILES:
        if pattern.fullmatch(path):
            return source
    return None


def find_generated(paths: list[str]) -> list[tuple[str, str]]:
    """Return [(path, source)] for the generated files among paths."""
    return [(path, source) for path in paths if (source := generated_source(path))]


def git_changed_paths(base: str, head: str) -> list[str]:
    """Return every path changed between base...head, both sides of a rename included."""
    out = subprocess.check_output(
        ["git", "diff", "--name-only", "--no-renames", "-z", f"{base}...{head}", "--"]
    )
    return [os.fsdecode(path) for path in out.split(b"\0") if path]


def git_unified_diff(base: str, head: str) -> str:
    """Return unified-0 diff between base...head for content/."""
    return subprocess.check_output(
        ["git", "diff", "--unified=0", "--no-color", f"{base}...{head}", "--", "content/"],
        text=True,
        errors="ignore",
    )


def format_comment(
    images_found: list[str],
    references_found: list[str],
    doi_violations: list[DoiViolation],
    generated: list[tuple[str, str]] = (),
) -> str:
    """Render the PR comment body covering all content rules."""
    parts = [COMMENT_MARKER]

    if not images_found and not references_found and not doi_violations and not generated:
        parts.append(
            ":thumbsup: All content rules passed (WebP images/references, canonical `doi.org` links "
            "and no edits to generated files)."
        )
        return "\n".join(parts) + "\n"

    if generated:
        by_source: dict[str, list[str]] = {}
        for path, source in generated:
            by_source.setdefault(source, []).append(path)
        parts.append("### :warning: Generated files changed\n")
        parts.append(
            "A generator rewrites these files from their source, so a hand edit is lost on its next run. "
            "Fix the source and re-run the generator instead. "
            "If this PR commits fresh generator output, it is fine as it is.\n"
        )
        for source, paths in by_source.items():
            shown = ", ".join(f"`{path}`" for path in paths[:GENERATED_EXAMPLES])
            more = len(paths) - GENERATED_EXAMPLES
            if more > 0:
                shown += f" and {more} more"
            parts.append(f"- {shown}: from {source}")
        parts.append("")

    if doi_violations:
        parts.append("### :warning: Direct publisher URLs with embedded DOIs detected\n")
        parts.append(
            "Publisher sites frequently block automated link checkers with HTTP 403 and can "
            "change URL structure over time. Please replace these with canonical `https://doi.org/...` links:\n"
        )
        parts.append("| Location | Publisher URL | Replace with |")
        parts.append("|---|---|---|")
        for v in doi_violations:
            parts.append(f"| `{v.path}:{v.line}` | `{v.url}` | `{v.replacement}` |")
        parts.append("")

    if images_found or references_found:
        parts.append("### :warning: Image files/references in png/jpg format detected\n")
        parts.append(
            "Images shown on pages are WebP, so please convert these and update the references. "
            "Share images and generated files can stay: see AGENTS.md.\n"
        )
        if images_found:
            parts.append("**Image files:**")
            for img in images_found:
                parts.append(f"- {img}")
            parts.append("")
        if references_found:
            parts.append("**References to image files:**")
            for ref in references_found:
                parts.append(f"- {ref}")
            parts.append("")

    return "\n".join(parts).rstrip() + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check PR content rules.")
    parser.add_argument("--base", required=True, help="Base commit/ref for the PR diff.")
    parser.add_argument("--head", default="HEAD", help="Head commit/ref (default: HEAD).")
    parser.add_argument(
        "--github-output",
        default=os.getenv("GITHUB_OUTPUT"),
        help="Optional GITHUB_OUTPUT file to write comment and failed flags.",
    )
    parser.add_argument(
        "--fail-on-doi",
        action="store_true",
        help="Exit non-zero if publisher-DOI URLs are found (off by default; advisory only).",
    )
    args = parser.parse_args(argv)

    changed = git_changed_files(args.base, args.head)
    images_found, references_found = check_images(changed)
    diff_text = git_unified_diff(args.base, args.head)
    doi_violations = find_publisher_doi_in_diff(diff_text)
    generated = find_generated(git_changed_paths(args.base, args.head))

    comment = format_comment(images_found, references_found, doi_violations, generated)

    print(comment)

    if args.github_output:
        delimiter = "CONTENT_RULES_EOF"
        with open(args.github_output, "a", encoding="utf-8") as fh:
            fh.write(f"comment<<{delimiter}\n{comment}{delimiter}\n")

    if doi_violations and args.fail_on_doi:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

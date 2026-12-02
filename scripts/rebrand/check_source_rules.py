#!/usr/bin/env python3
"""Source rules for the redesign branch: template links and generated content.

Run: python3 scripts/rebrand/check_source_rules.py [--base origin/main]

1. Templates and menus must not hard-code forrt.org URLs for this site's own pages:
   use relref in templates, which fails the build when a page is missing, and a site path
   in menus. Links to sister sites are fine, as is FORRT's address in structured data.
2. Generated paths (CONTRIBUTING.md) must not change on the branch, as a hand edit is
   lost when the generator next runs. Compared with the merge base, so main's own updates
   arriving through a merge do not count. A PR into the redesign branch that merges main
   (--base is then the redesign branch) may bring main's generated files with it: a path
   that matches, byte for byte, the newest main commit the branch contains (--main) is
   not an edit. Any other difference still is. The first output of a generator the branch adds
   (NEW_OUTPUTS) may be added, and retired outputs listed in REMOVED_OUTPUTS may be deleted
   (temporary until main drops them), but neither may be edited by hand afterwards.
"""

import argparse
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from preview_paths import load_sister_sites  # noqa: E402

ABSOLUTE = re.compile(r"https?://(?:www\.)?forrt\.org(/[^\s\"'<>)}]*)?")
SCANNED = ("layouts", "config/_default/menus.toml")
# Generated paths from CONTRIBUTING.md and AGENTS.md, including announcement bundles.
GENERATED = re.compile(
    r"^(content/curated_resources/(?!_index\.md$)"
    r"|content/glossary/(?!_build_references\.py$|_create_glossaries\.py$)"  # its generators sit beside their output
    r"|content/post/[^/]+/"
    r"|content/contributors/tenzing\.md$"
    r"|content/contributor-analysis/"
    r"|content/publications/citation_chart\.webp$"
    r"|content/replication-hub/flora/_index\.md$"
    r"|content/clusters/cluster-\d+/index\.md$"
    r"|content/about/steering-committee/index\.md$"
    r"|static/data/"
    r"|static/partials/"
    r"|scripts/forrt_contribs/contributors_cache\.csv$"
    r"|data/(?!partners\.json$|publications\.yaml$|themes/|fonts/)[^/]+$)"
)

# First outputs of generators, or of outputs newly added to a generator, on the branch; main has no copy yet.
NEW_OUTPUTS = {
    "data/open_research_games.json",
    "data/scholar_citations.json",
    "data/citation_oa.json",
    "data/community_map.json",
    "static/data/nowherelab_members.json",
    "data/lesson_activities.json",
}
# Retired generated files deliberately removed on the branch so they stop being served;
# temporary until main removes them too (keep narrow, do not use for ordinary edits).
REMOVED_OUTPUTS = {"static/data/open_research_games.json"}


def repo_files(root="."):
    for entry in SCANNED:
        path = os.path.join(root, entry)
        if os.path.isfile(path):
            yield path
        for directory, _, names in os.walk(path):
            for name in names:
                yield os.path.join(directory, name)


def absolute_url_findings(root=".", sisters=None):
    sisters = load_sister_sites() if sisters is None else sisters
    findings = []
    for path in repo_files(root):
        with open(path, encoding="utf-8", errors="replace") as handle:
            for number, line in enumerate(handle, 1):
                for match in ABSOLUTE.finditer(line):
                    tail = (match.group(1) or "").strip("/")
                    if tail.split("/", 1)[0] in sisters:
                        continue
                    # An organisation's identity in schema.org records is its address.
                    if not tail and re.search(r"\"url\"", line):
                        continue
                    findings.append(f"{path}:{number}: {match.group(0)}")
    return findings


def is_allowed_generated_change(status, paths):
    """Return True when a git diff --name-status entry is an explicitly allowed addition or removal."""
    if status == "A" and len(paths) == 1 and paths[0] in NEW_OUTPUTS:
        return True
    if status == "D" and len(paths) == 1 and paths[0] in REMOVED_OUTPUTS:
        return True
    return False


def git(*args, cwd=None):
    return subprocess.check_output(["git", "-c", "core.quotepath=false", *args], text=True, cwd=cwd)


def generated_edits(base, main="origin/main", cwd=None):
    merge_base = git("merge-base", base, "HEAD", cwd=cwd).strip()
    changed = git("diff", "--name-status", merge_base, "HEAD", cwd=cwd).splitlines()
    # The newest main commit merged into HEAD: its generated files arrive verbatim, so a path the branch
    # leaves identical to it is main's update, not a hand edit. Fails (non-zero exit) if main is unknown.
    merged_main = git("merge-base", main, "HEAD", cwd=cwd).strip()
    differs_from_main = set(git("diff", "--name-only", "--no-renames", merged_main, "HEAD", cwd=cwd).splitlines())
    edits = []
    for line in changed:
        status, *paths = line.split("\t")
        # A rename lists both paths; moving a generated file away is an edit too.
        if not any(GENERATED.match(path) for path in paths) or is_allowed_generated_change(status, paths):
            continue
        if not any(path in differs_from_main for path in paths):
            continue
        edits.append(paths[-1])
    return edits


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", default="origin/main")
    parser.add_argument("--main", default="origin/main", help="main, whose generated files may arrive through a merge")
    args = parser.parse_args()

    absolute = absolute_url_findings()
    print(f"Hard-coded forrt.org URLs in templates and menus: {len(absolute)}")
    for finding in absolute:
        print(f"  {finding[:200]}")

    edits = generated_edits(args.base, args.main)
    print(f"Generated paths changed on this branch: {len(edits)}")
    for path in edits:
        print(f"  {path}")

    sys.exit(1 if absolute or edits else 0)


if __name__ == "__main__":
    main()

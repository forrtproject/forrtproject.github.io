#!/usr/bin/env python3
"""Compare a redesign build with a reference build, made from the same data.

Run: python3 scripts/rebrand/compare_builds.py <reference-dir> <candidate-dir>

Fails if an address changes (a page, feed, sitemap or data file appears or goes),
if a structured-data count falls, or if a page's SEO tags change (except same-image
WebP-to-PNG/JPEG social derivatives and their size/type tags, and main's default share
image becoming a brick tray). New assets such as
fonts and bundles are listed and allowed. Agreed exceptions go in allowed_changes.txt
beside this script, one normalised path or glob per line, with a comment saying why. A glob
suits a collection whose size changes with the data, such as numbered pages.

Pass --paths-only to compare against a stored paths.txt from the baseline instead of a
build. Generated collections keep changing, so this is for records and local checks.
"""

import argparse
import os
import re
import sys
from urllib.parse import unquote, urlsplit

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from site_inventory import PAGE_SUFFIXES, inventory, normalise_path  # noqa: E402

MAX_LISTED = 40
HERE = os.path.dirname(os.path.abspath(__file__))


def load_allowed(path=os.path.join(HERE, "allowed_changes.txt")):
    if not os.path.exists(path):
        return set()
    with open(path, encoding="utf-8") as handle:
        lines = (line.split("#", 1)[0].strip() for line in handle)
        return {line for line in lines if line}


def is_allowed(path, allowed):
    """Exact paths and globs. `*` stops at a slash, so a glob cannot hide a deeper route."""
    return path in allowed or any(
        re.fullmatch(re.escape(pattern).replace(r"\*", "[^/]*"), path) for pattern in allowed if "*" in pattern
    )


def compare_paths(reference, candidate, allowed=frozenset()):
    """Return (removed, added_addresses, added_assets) as sorted lists."""
    before = {normalise_path(path) for path in reference}
    after = {normalise_path(path) for path in candidate}
    removed = sorted(path for path in before - after if not is_allowed(path, allowed))
    added = sorted(path for path in after - before if not is_allowed(path, allowed))
    addresses = [path for path in added if path.endswith(PAGE_SUFFIXES)]
    assets = [path for path in added if not path.endswith(PAGE_SUFFIXES)]
    return removed, addresses, assets


def compare_structured(reference, candidate):
    """Return a list of (group, type, before, after) where a count fell."""
    drops = []
    for group, counts in reference.items():
        for kind, count in counts.items():
            now = candidate.get(group, {}).get(kind, 0)
            if now < count:
                drops.append((group, kind, count, now))
    return drops


def _without_edit_date(tags):
    return [re.sub(r'"dateModified":\s*"[^"]*",?', "", tag) for tag in tags if not tag.startswith("article:modified_time")]


def _social_derivative(original, derivative):
    """A format-only Hugo derivative of the same WebP, including static imports."""
    before, after = urlsplit(original), urlsplit(derivative)
    if (before.scheme, before.netloc, before.query, before.fragment) != (after.scheme, after.netloc, after.query, after.fragment):
        return False
    if not before.path.lower().endswith(".webp") or not after.path.lower().endswith((".png", ".jpg", ".jpeg")):
        return False
    if not re.search(r"_hu_?[0-9a-f]{8,}$", os.path.splitext(unquote(after.path))[0]):
        return False
    # Hugo retains the source basename and adds a processing hash. Static sources
    # enter the pipeline under social/; preview prefixes and all other path parts stay.
    def stem(path):
        return re.sub(r"_hu_?[0-9a-f]{8,}$", "", unquote(os.path.splitext(path)[0]))

    source, target = stem(before.path), stem(after.path)
    return target == source or target.replace("/social/", "/", 1) == source


def _equivalent_social_images(before, after):
    """Normalize only recognized WebP conversions and their size/type companions.

    Alt text, every other tag, and PNG/JPEG-to-PNG/JPEG changes still compare exactly.
    Duplicate image tags are deliberately left for the ordinary comparison.
    """
    for key in ("og:image", "twitter:image"):
        old = [tag[len(key) + 1:] for tag in before if tag.startswith(key + "=")]
        new = [tag[len(key) + 1:] for tag in after if tag.startswith(key + "=")]
        if len(old) != 1 or len(new) != 1 or not _social_derivative(old[0], new[0]):
            continue
        companions = {key + ":" + name for name in ("width", "height", "type")}
        old_keys = [tag.partition("=")[0] for tag in before if tag.partition("=")[0] in companions]
        new_keys = [tag.partition("=")[0] for tag in after if tag.partition("=")[0] in companions]
        # Open Graph needs all three fields. Twitter emits none, but any supplied
        # companions must remain present exactly once on both sides.
        if (sorted(old_keys) != sorted(new_keys) or len(set(old_keys)) != len(old_keys)
                or (key == "og:image" and set(old_keys) != companions)):
            continue
        before = [tag for tag in before if tag.partition("=")[0] not in companions]
        after = [key + "=" + old[0] if tag.startswith(key + "=") else tag
                 for tag in after if tag.partition("=")[0] not in companions]
    return before, after


# A space just inside an opening bracket or quote, as in "( https://…": Markdown links left one there until #1243.
_OPENER_SPACE = re.compile(r"""([(\[“«]|(?:^|(?<=\s))")\s+""")


def _same_description(old, new):
    """True when two descriptions differ only by spaces just inside an opening bracket or quote. Losing such a space
    can move the cut of a long description ("…") on by a word, so the cut text may then end one or two words later."""
    removed = len(_OPENER_SPACE.findall(old)) + len(_OPENER_SPACE.findall(new))
    old, new = _OPENER_SPACE.sub(r"\1", old), _OPENER_SPACE.sub(r"\1", new)
    if old == new:
        return True
    # A later cut is only explained by a removed space; without one, any difference is a real edit.
    if not removed:
        return False
    stems = [text[:-1].rstrip() if text.endswith("…") else text for text in (old, new)]
    short = 0 if len(stems[0]) < len(stems[1]) else 1
    shorter, longer = stems[short], stems[1 - short]
    # Only a cut description may end earlier than the other, and only by a word or two.
    return (old, new)[short].endswith("…") and longer.startswith(shorter) and len(longer[len(shorter):].split()) <= 2


def _equivalent_descriptions(before, after):
    """Treat a description as unchanged when it only lost a space inside a bracket or quote (_same_description).
    Every other tag, and any description that changed otherwise, still compares exactly."""
    for key in ("description", "og:description", "twitter:description"):
        old = [tag for tag in before if tag.partition("=")[0] == key]
        new = [tag for tag in after if tag.partition("=")[0] == key]
        if len(old) == 1 and len(new) == 1 and old != new and _same_description(old[0][len(key) + 1:], new[0][len(key) + 1:]):
            after = [old[0] if tag == new[0] else tag for tag in after]
    return before, after


# The share image of a page without one of its own: main's single default, or one of the Doors brick trays, which
# site_head.html picks by a hash of the page's path. Each with its own alt text.
_OLD_DEFAULT_IMAGE = re.compile(r".*/img/forrt-share\.png")
_OLD_DEFAULT_ALT = "FORRT - Framework for Open and Reproducible Research Training"
_TRAY_IMAGE = re.compile(r".*/images/share/tray-[0-9]{2}_hu_?[0-9a-f]{8,}\.png")
_TRAY_ALT = "The FORRT logo on a tray of studded bricks"


def _without_default_images(before, after):
    """Drop the default share images and their alt texts where main's default became a tray, and nothing else."""
    def drop(tags, pattern, alt):
        dropped = []
        for key in ("og:image", "twitter:image"):
            images = [tag for tag in tags if tag.startswith(key + "=")]
            alts = [tag for tag in tags if tag.startswith(key + ":alt=")]
            # Duplicate tags are left for the ordinary comparison.
            if len(images) != 1 or not pattern.fullmatch(images[0][len(key) + 1:]) or alts != [f"{key}:alt={alt}"]:
                return None
            dropped += images + alts
        return [tag for tag in tags if tag not in dropped]

    old, new = drop(before, _OLD_DEFAULT_IMAGE, _OLD_DEFAULT_ALT), drop(after, _TRAY_IMAGE, _TRAY_ALT)
    return (before, after) if old is None or new is None else (old, new)


def _with_new_organization_image(tags):
    """The organisation's structured data on the home page carries the site's default image, which has a new file."""
    old, new = '/img/forrt-share.png"', '/img/forrt-share-logo.png"'
    return sorted(re.sub(r'("image":"[^"]*)' + re.escape(old), lambda m: m.group(1) + new, tag)
                  if '"@type":"EducationalOrganization"' in tag else tag for tag in tags)


def compare_heads(reference, candidate, allowed=frozenset()):
    """Return {path: (only_before, only_after)} for pages whose SEO tags differ."""
    changes = {}
    for path, tags in reference.items():
        if path not in candidate or is_allowed(path, allowed):
            continue
        # A page's modified date follows its last edit, which is the sitemap check's concern.
        before = _without_edit_date(tags)
        after = _without_edit_date(candidate[path])
        before, after = _equivalent_social_images(before, after)
        before, after = _equivalent_descriptions(before, after)
        before, after = _without_default_images(before, after)
        before, after = _with_new_organization_image(before), sorted(after)
        if before != after:
            before, after = set(before), set(after)
            changes[path] = (sorted(before - after), sorted(after - before))
    return changes


def _show(title, items):
    print(f"\n{title}: {len(items)}")
    for item in items[:MAX_LISTED]:
        print(f"  {item}")
    if len(items) > MAX_LISTED:
        print(f"  ... and {len(items) - MAX_LISTED} more")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", help="reference build, or paths.txt with --paths-only")
    parser.add_argument("candidate", help="redesign build")
    parser.add_argument("--paths-only", action="store_true")
    args = parser.parse_args()

    allowed = load_allowed()
    # Agreed exceptions do not count towards structured data on either side.
    skip = lambda path: is_allowed(path, allowed)  # noqa: E731
    candidate = inventory(args.candidate, skip)
    if args.paths_only:
        with open(args.reference, encoding="utf-8") as handle:
            reference = {"paths": handle.read().split("\n"), "structured_data": {}, "seo_heads": {}}
        reference["paths"] = [path for path in reference["paths"] if path]
    else:
        reference = inventory(args.reference, skip)

    removed, addresses, assets = compare_paths(reference["paths"], candidate["paths"], allowed)
    drops = compare_structured(reference["structured_data"], candidate["structured_data"])
    heads = compare_heads(reference["seo_heads"], candidate["seo_heads"], allowed)

    print(f"Reference: {len(reference['paths'])} files. Candidate: {len(candidate['paths'])} files.")
    _show("Removed paths", removed)
    _show("Added addresses", addresses)
    _show("Added assets (allowed)", assets)
    _show("Structured-data counts that fell", [f"{g} / {k}: {a} -> {b}" for g, k, a, b in drops])
    _show("Invalid JSON-LD", candidate["invalid_json_ld"])
    _show("Pages whose SEO tags changed", sorted(heads))
    for path in sorted(heads)[:5]:
        only_before, only_after = heads[path]
        print(f"\n  {path}")
        for tag in only_before[:6]:
            print(f"    - {tag[:160]}")
        for tag in only_after[:6]:
            print(f"    + {tag[:160]}")

    failed = removed or addresses or drops or heads or candidate["invalid_json_ld"]
    print("\nFAILED" if failed else "\nOK: the URL list, structured data and SEO tags match.")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()

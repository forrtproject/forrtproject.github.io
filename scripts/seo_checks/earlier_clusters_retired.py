"""Earlier FORRT clusters redirect to /clusters/ and stay out of the sitemap.

The retired `FORRT_clusters` taxonomy (/forrt_clusters/ and its 7 earlier topic
slugs) must publish static redirect stubs via `redirect_page.html` pointing to
`/clusters/` and the matching `/clusters/cluster-N/` pages, leave no taxonomy
XML feed behind, and not appear in `sitemap.xml`.
"""

import os
from urllib.parse import urlparse

from seo_checks.sitemap_noindex import sitemap_paths

PROD_HOSTS = {"forrt.org", "www.forrt.org"}
STAGING_HOSTS = {"staging.forrt.org"}

EXPECTED_REDIRECTS = {
    "forrt_clusters/index.html": "/clusters/",
    "forrt_clusters/reproducibility-and-replicability-knowledge/index.html": "/clusters/cluster-1/",
    "forrt_clusters/conceptual-and-statistical-knowledge/index.html": "/clusters/cluster-2/",
    "forrt_clusters/preregistration/index.html": "/clusters/cluster-4/",
    "forrt_clusters/reproducible-analyses/index.html": "/clusters/cluster-5/",
    "forrt_clusters/open-data-and-materials/index.html": "/clusters/cluster-6/",
    "forrt_clusters/replication-research/index.html": "/clusters/cluster-8/",
    "forrt_clusters/academic-life-and-culture/index.html": "/clusters/cluster-9/",
}


def _matches_expected_target(url, expected_path):
    if not url:
        return False
    parsed = urlparse(url)
    host = parsed.netloc.lower()
    if parsed.scheme != "https" or parsed.query or parsed.fragment:
        return False
    if host in PROD_HOSTS:
        return parsed.path == expected_path
    if host in STAGING_HOSTS:
        return parsed.path == expected_path or parsed.path.endswith(expected_path)
    return False


def check(site):
    pages_by_path = {p.path: p for p in site.pages}
    failures = []

    for old_path, expected_path in EXPECTED_REDIRECTS.items():
        page = pages_by_path.get(old_path)
        if page is None:
            failures.append(f"{old_path} (missing redirect stub)")
            continue
        target = page.canonical
        if (not _matches_expected_target(target, expected_path)
                or page.refreshes != [f"0; url={target}"]
                or target not in page.anchors):
            failures.append(
                f"{old_path} (expected instant redirect, canonical URL and fallback link to {expected_path})"
            )

    legacy_dir = os.path.join(site.public_dir, "forrt_clusters")
    if os.path.isdir(legacy_dir):
        for root, _, files in os.walk(legacy_dir):
            for name in sorted(files):
                if name.endswith(".xml"):
                    rel = os.path.relpath(os.path.join(root, name), site.public_dir).replace(os.sep, "/")
                    failures.append(f"{rel} (retired taxonomy feed still generated)")

    try:
        listed = sitemap_paths(site.public_dir)
    except FileNotFoundError:
        failures.append("sitemap.xml (not found)")
    else:
        for path in listed:
            normalized = path.rstrip("/") + "/"
            if "/forrt_clusters/" in normalized.lower():
                failures.append(f"sitemap.xml (lists retired path {path})")

    return failures

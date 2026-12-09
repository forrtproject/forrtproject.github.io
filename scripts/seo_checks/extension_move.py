"""The old extension page redirects to FORRT ORE.

The old browser extension page redirects to FORRT ORE and carries its social
card outside staging. Staging leaves the separate extension site intact, and
robots.txt drops the retired extension sitemap URL.
"""

import os

CARD_TITLE = "FORRT ORE — the Open Research Extension"
CARD_DESCRIPTION = (
    "A free browser extension that shows replications, retractions, PubPeer discussion "
    "and open-access copies for every paper you read."
)
CARD_IMAGE = "https://forrt.org/forrt-ore/img/og-card.png"
CARD_METADATA = {
    "og:title": CARD_TITLE,
    "og:description": CARD_DESCRIPTION,
    "og:image": CARD_IMAGE,
    "og:image:type": "image/png",
    "og:image:width": "1200",
    "og:image:height": "630",
    "twitter:card": "summary_large_image",
    "twitter:title": CARD_TITLE,
    "twitter:description": CARD_DESCRIPTION,
    "twitter:image": CARD_IMAGE,
}


def check(site):
    public_dir = site.public_dir
    target = "https://forrt.org/forrt-ore/"
    old_path = "chromium-extension/index.html"
    failures = []
    staging = False
    robots_path = os.path.join(public_dir, "robots.txt")
    if not os.path.isfile(robots_path):
        failures.append("robots.txt (missing)")
    else:
        retired_sitemap = "https://forrt.org/chromium-extension/sitemap.xml"
        with open(robots_path, encoding="utf-8") as handle:
            for line in handle:
                directive, _, value = line.split("#", 1)[0].partition(":")
                directive = directive.strip().lower()
                value = value.strip()
                if directive == "disallow" and value == "/":
                    staging = True
                if directive == "sitemap" and value == retired_sitemap:
                    failures.append("robots.txt (lists the retired extension sitemap)")

    if staging:
        if os.path.exists(os.path.join(public_dir, "chromium-extension")):
            failures.append("chromium-extension/ (staging build would replace the extension site)")
    else:
        redirect = next((p for p in site.pages if p.path == old_path), None)
        if (redirect is None or redirect.refreshes != [f"0; url={target}"]
                or redirect.canonical != target or target not in redirect.anchors):
            failures.append(f"{old_path} (missing instant redirect, canonical URL or fallback link)")
        elif any(redirect.meta.get(key) != value for key, value in CARD_METADATA.items()):
            failures.append(f"{old_path} (link preview does not show the FORRT ORE card)")
    return failures

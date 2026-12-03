"""Every citation has a local reference target (#200).

Each a.cite links to #ref-<key>, and that id exists on the same page. A citation
with data-cite links to that key's reference (data-reference). No reference's
data-source cuts its DOI short.
"""

from urllib.parse import unquote


def check(site):
    failures = []
    for p in site.pages:
        for href, key in p.citations:
            if not href.startswith("#ref-") or unquote(href[1:]) not in p.ids:
                failures.append("%s (%s)" % (p.path, href or "missing href"))
            elif key and (href != "#ref-" + key or key not in p.references):
                failures.append("%s (data-cite=%s)" % (p.path, key))
        for src, inner_urls in p.reference_sources:
            if src.count("(") != src.count(")"):
                failures.append("%s (truncated data-source=%s)" % (p.path, src))
                continue
            for url in inner_urls:
                url = url.rstrip(".,;]")
                while url.endswith(")") and url.count(")") > url.count("("):
                    url = url[:-1]
                if url.startswith(src) and len(url) > len(src):
                    tail = url[len(src):]
                    if tail != "/" and not tail.startswith("#"):
                        failures.append("%s (truncated data-source=%s)" % (p.path, src))
                        break
    return failures

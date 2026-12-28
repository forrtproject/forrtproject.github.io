"""Check a bulk submission against a fresh FORRT Database 2.0 CSV export."""

import argparse
import csv
from datetime import datetime, timezone
from pathlib import Path
import re
from urllib.parse import quote, unquote, urlsplit


TEMPLATE = Path(__file__).with_name("template.csv")
# The form includes instructions after these field names in the exported header.
QUESTIONS = ("URL/DOI", "Material Type", "FORRT Clusters ", "User Tags")
DOI_HOSTS = {"doi.org", "dx.doi.org"}
REVIEW_FIELDS = {"Timestamp", "Exclude", "Approved", "FORRT_Clusters_New"}


def short_name(header):
    for question in QUESTIONS:
        if header.startswith(question):
            return "URL" if question == "URL/DOI" else question.strip()
    return header


def doi_value(value):
    """Accept a bare DOI, doi: prefix or resolver URL. Check shape, not registration."""
    if not value:
        return ""
    value = re.sub(r"^doi:\s*", "", value, flags=re.I)
    if re.match(r"^https?://", value, re.I):
        parts = urlsplit(value)
        if parts.netloc.lower() not in DOI_HOSTS:
            raise ValueError("expected a DOI or doi.org link")
        value = unquote(parts.path[1:])
    if not re.fullmatch(r"10\.\d{4,9}/[^\s<>]+", value):
        raise ValueError("invalid DOI")
    return value.lower()


def url_key(url):
    """Ignore scheme and a final slash for matching. Keep paths and queries distinct."""
    parts = urlsplit(url)
    if (parts.scheme not in {"http", "https"} or not parts.hostname
            or parts.username is not None or re.search(r"[\s<>\\]", url)):
        raise ValueError("expected one complete http(s) URL")
    port = parts.port  # Also rejects invalid ports.
    if port == {"http": 80, "https": 443}[parts.scheme]:
        port = None
    return (parts.hostname, port, parts.path.rstrip("/"), parts.query)


def links(url, doi):
    if re.match(r"^(10\.|doi:|https?://(?:dx\.)?doi\.org/)", url, re.I):
        identifier = doi_value(url)
        if doi and doi != identifier:
            raise ValueError("URL and DOI give different DOIs")
        doi, url = identifier, ""
    if not (url or doi):
        raise ValueError("supply a URL or DOI")
    if not url:
        url = "https://doi.org/" + quote(doi, safe="/:;()")
    return url, doi, url_key(url)


def existing(reader):
    seen = {}
    for number, row in enumerate(reader, 2):
        label = f"source row {number}"
        if None in row or None in row.values():
            raise ValueError(f"{label} has the wrong number of columns")
        # Try both independently. A malformed legacy cell must not hide its neighbour.
        try:
            doi = doi_value(row["DOI"].strip())
            if doi:
                seen.setdefault(doi, label)
        except ValueError:
            pass
        try:
            _, doi, key = links(row["URL"].strip(), "")
            seen.setdefault(key, label)
            if doi:
                seen.setdefault(doi, label)
        except ValueError:
            pass
    if not seen:
        raise ValueError("no usable links in the source export")
    return seen


def prepare(batch, source, output):
    with TEMPLATE.open() as f:
        fields = next(csv.reader(f))
    with source.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, strict=True)
        headers = reader.fieldnames or []
        names = [short_name(h) for h in headers]
        required = set(fields) | REVIEW_FIELDS
        if len(set(names)) != len(names) or not required.issubset(names):
            raise ValueError("check the source export and column names")
        reader.fieldnames = names
        seen = existing(reader)

    rows, errors = [], []
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    with batch.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, strict=True)
        if sorted(reader.fieldnames or []) != sorted(fields):
            raise ValueError("use the template headers exactly once each")
        for number, row in enumerate(reader, 2):
            label = f"batch row {number}"
            try:
                if None in row or None in row.values():
                    raise ValueError("wrong number of columns")
                row = {k: v.strip() for k, v in row.items()}
                for field, value in row.items():
                    if field not in {"URL", "DOI"} and not value:
                        raise ValueError(f"missing {field}")
                    if value.startswith(("=", "+", "-", "@")):
                        raise ValueError(f"check possible spreadsheet formula in {field}")
                if not any(c.isalnum() for c in row["Title"]):
                    raise ValueError("title would give an empty filename")
                url, doi, key = links(row["URL"], doi_value(row["DOI"]))
                row.update(URL=url, DOI=doi, Timestamp=stamp)
                for kind, value in (("DOI", doi), ("URL", key)):
                    if value and value in seen:
                        errors.append(f"{label}: {kind} matches {seen[value]}")
                    if value:
                        seen.setdefault(value, label)
                rows.append(row)
            except ValueError as error:
                errors.append(f"{label}: {error}")
    if errors:
        raise ValueError("\n".join(errors))
    if not rows:
        raise ValueError("empty submission")

    with output.open("x", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=names)
        writer.writerow(dict(zip(names, headers)))
        writer.writerows(rows)
    return len(rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("batch", "source", "output"):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    try:
        count = prepare(args.batch, args.source, args.output)
    except (ValueError, OSError, csv.Error) as error:
        parser.exit(1, f"{error}\n")
    print(f"Wrote {count} unapproved rows to {args.output} for curator review.")

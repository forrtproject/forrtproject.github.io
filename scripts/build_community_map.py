#!/usr/bin/env python3
"""Build data/community_map.json from FORRT contributors' public ORCID and OpenAlex affiliations.

Sources (zero secrets required):
  1. scripts/forrt_contribs/contributors_cache.csv (refreshed daily by scripts/forrt_contribs/tenzing.py)
  2. Published FORRT Lead Tenzing sheet (EXTRA_ROLES_URL, same public CSV as tenzing.py)
  3. Published FORRT Steering Committee personal details sheet (SC_PERSONAL_CSV_URL)
  4. Local author profiles under content/authors/*/_index.md

For each unique valid ORCID iD (excluding FORRT's own organisational ORCID), the script
resolves a canonical city, country, and coordinates using:
  - ORCID Public API v3.0 (/v3.0/{orcid}/record): current employment, current education,
    past affiliations, and country-only addresses
  - OpenAlex Authors API (/authors?filter=orcid:...): recent institutional affiliation
    when an ORCID profile has no current affiliation (or as a tiebreaker for undated ties)
  - OpenAlex Institutions API & ROR API v2: canonical GeoNames city, country, and lat/lon
    from ROR, GRID, FundRef, or exact country-matched organisation affiliation
  - OpenStreetMap Nominatim (polite 1 req/s fallback): remaining free-text ORCID cities

Results are cached incrementally in scripts/forrt_contribs/community_map_cache.json
(default 90-day TTL) so daily runs only query new or stale ORCIDs and never overwrite
data/community_map.json if external APIs are temporarily unavailable.

Usage:
    python3 scripts/build_community_map.py [--max-age-days 90] [--refresh] [--offline]
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import concurrent.futures
import csv
from datetime import date, timedelta
import io
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request

ROOT_DIR = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT = ROOT_DIR / "data" / "community_map.json"
DEFAULT_CACHE = ROOT_DIR / "scripts" / "forrt_contribs" / "community_map_cache.json"
DEFAULT_CONTRIBUTORS_CSV = ROOT_DIR / "scripts" / "forrt_contribs" / "contributors_cache.csv"
DEFAULT_AUTHORS_DIR = ROOT_DIR / "content" / "authors"

FORRT_ORG_ORCID = "0000-0002-7562-5342"
ORCID_RE = re.compile(r"(\d{4}-\d{4}-\d{4}-\d{3}[\dX])", re.I)
ORCID_15_RE = re.compile(r"\b(\d{3}-\d{4}-\d{4}-\d{3}[\dX])\b", re.I)
ORCID_16_RE = re.compile(r"\b(\d{15}[\dX])\b", re.I)

USER_AGENT = "FORRT-Website/1.0 (https://forrt.org; mailto:info@forrt.org)"
MAILTO = "info@forrt.org"
OPENALEX_BATCH = 40
OPENALEX_INST_BATCH = 50
CACHE_VERSION = 1

# Same public CSV URLs used by scripts/forrt_contribs/tenzing.py and scripts/generate_sc_profiles.py.
EXTRA_ROLES_URL = (
    "https://docs.google.com/spreadsheets/d/e/"
    "2PACX-1vSCsxHTnSSjYqhQSR2kT3gIYg82HiODjPat9y2TFPrZESYWxz4k8CZsOesXPD3C5dngZEGujtKmNZsa"
    "/pub?output=csv"
)
SC_PERSONAL_CSV_URL = (
    "https://docs.google.com/spreadsheets/d/e/"
    "2PACX-1vTbY9_zqSqjCEnGlWMgRYkgd0_tJzXVY2efoqQ3TcPC0eIqIOxVnVHVM7lYpgpZRalacEznJpWDalHi"
    "/pub?output=csv"
)

BAD_CITY_TOKENS = {
    "n/a", "na", "none", "null", "unknown", "unknown city", "-", ".", "online", "remote", "global",
}

# Canonical English names for ISO 3166-1 alpha-2 codes so ROR, OpenAlex, Nominatim, and
# country-only ORCID addresses agree on one spelling (e.g. "Netherlands", not "The Netherlands").
COUNTRY_NAMES = {
    "AE": "United Arab Emirates", "AF": "Afghanistan", "AL": "Albania", "AM": "Armenia",
    "AO": "Angola", "AR": "Argentina", "AT": "Austria", "AU": "Australia", "AW": "Aruba",
    "AZ": "Azerbaijan", "BA": "Bosnia and Herzegovina", "BD": "Bangladesh", "BE": "Belgium",
    "BG": "Bulgaria", "BH": "Bahrain", "BO": "Bolivia", "BR": "Brazil", "BW": "Botswana",
    "BY": "Belarus", "CA": "Canada", "CH": "Switzerland", "CL": "Chile", "CM": "Cameroon",
    "CN": "China", "CO": "Colombia", "CR": "Costa Rica", "CU": "Cuba", "CY": "Cyprus",
    "CZ": "Czechia", "DE": "Germany", "DK": "Denmark", "DO": "Dominican Republic",
    "DZ": "Algeria", "EC": "Ecuador", "EE": "Estonia", "EG": "Egypt", "ES": "Spain",
    "ET": "Ethiopia", "FI": "Finland", "FR": "France", "GB": "United Kingdom", "GE": "Georgia",
    "GH": "Ghana", "GR": "Greece", "GT": "Guatemala", "HK": "Hong Kong", "HN": "Honduras",
    "HR": "Croatia", "HU": "Hungary", "ID": "Indonesia", "IE": "Ireland", "IL": "Israel",
    "IN": "India", "IQ": "Iraq", "IR": "Iran", "IS": "Iceland", "IT": "Italy", "JM": "Jamaica",
    "JO": "Jordan", "JP": "Japan", "KE": "Kenya", "KG": "Kyrgyzstan", "KH": "Cambodia",
    "KR": "South Korea", "KW": "Kuwait", "KZ": "Kazakhstan", "LB": "Lebanon", "LK": "Sri Lanka",
    "LT": "Lithuania", "LU": "Luxembourg", "LV": "Latvia", "LY": "Libya", "MA": "Morocco",
    "MD": "Moldova", "ME": "Montenegro", "MK": "North Macedonia", "ML": "Mali", "MM": "Myanmar",
    "MN": "Mongolia", "MO": "Macao", "MT": "Malta", "MU": "Mauritius", "MW": "Malawi",
    "MX": "Mexico", "MY": "Malaysia", "MZ": "Mozambique", "NA": "Namibia", "NG": "Nigeria",
    "NI": "Nicaragua", "NL": "Netherlands", "NO": "Norway", "NP": "Nepal", "NZ": "New Zealand",
    "OM": "Oman", "PA": "Panama", "PE": "Peru", "PH": "Philippines", "PK": "Pakistan",
    "PL": "Poland", "PR": "Puerto Rico", "PS": "Palestine", "PT": "Portugal", "PY": "Paraguay",
    "QA": "Qatar", "RO": "Romania", "RS": "Serbia", "RU": "Russia", "RW": "Rwanda",
    "SA": "Saudi Arabia", "SD": "Sudan", "SE": "Sweden", "SG": "Singapore", "SI": "Slovenia",
    "SK": "Slovakia", "SN": "Senegal", "SV": "El Salvador", "SY": "Syria", "TH": "Thailand",
    "TN": "Tunisia", "TR": "Türkiye", "TT": "Trinidad and Tobago", "TW": "Taiwan",
    "TZ": "Tanzania", "UA": "Ukraine", "UG": "Uganda", "US": "United States", "UY": "Uruguay",
    "UZ": "Uzbekistan", "VE": "Venezuela", "VN": "Vietnam", "YE": "Yemen", "ZA": "South Africa",
    "ZM": "Zambia", "ZW": "Zimbabwe",
}

COUNTRY_NAME_FIXES = {
    "The Netherlands": "Netherlands",
    "Turkey": "Türkiye",
    "Czech Republic": "Czechia",
    "United States of America": "United States",
}

# ISO 3166-1 alpha-2 -> inhabited continent, for the dynamic continent count in summary.
COUNTRY_CONTINENTS = {
    # Africa
    "AO": "AF", "BW": "AF", "CM": "AF", "DZ": "AF", "EG": "AF", "ET": "AF", "GH": "AF",
    "KE": "AF", "LY": "AF", "MA": "AF", "ML": "AF", "MU": "AF", "MW": "AF", "MZ": "AF",
    "NA": "AF", "NG": "AF", "RW": "AF", "SD": "AF", "SN": "AF", "TN": "AF", "TZ": "AF",
    "UG": "AF", "ZA": "AF", "ZM": "AF", "ZW": "AF",
    # Asia
    "AE": "AS", "AF": "AS", "AM": "AS", "AZ": "AS", "BD": "AS", "BH": "AS", "CN": "AS",
    "CY": "AS", "GE": "AS", "HK": "AS", "ID": "AS", "IL": "AS", "IN": "AS", "IQ": "AS",
    "IR": "AS", "JO": "AS", "JP": "AS", "KG": "AS", "KH": "AS", "KR": "AS", "KW": "AS",
    "KZ": "AS", "LB": "AS", "LK": "AS", "MM": "AS", "MN": "AS", "MO": "AS", "MY": "AS",
    "NP": "AS", "OM": "AS", "PH": "AS", "PK": "AS", "PS": "AS", "QA": "AS", "SA": "AS",
    "SG": "AS", "SY": "AS", "TH": "AS", "TR": "AS", "TW": "AS", "UZ": "AS", "VN": "AS",
    "YE": "AS",
    # Europe
    "AL": "EU", "AT": "EU", "BA": "EU", "BE": "EU", "BG": "EU", "BY": "EU", "CH": "EU",
    "CZ": "EU", "DE": "EU", "DK": "EU", "EE": "EU", "ES": "EU", "FI": "EU", "FR": "EU",
    "GB": "EU", "GR": "EU", "HR": "EU", "HU": "EU", "IE": "EU", "IS": "EU", "IT": "EU",
    "LT": "EU", "LU": "EU", "LV": "EU", "MD": "EU", "ME": "EU", "MK": "EU", "MT": "EU",
    "NL": "EU", "NO": "EU", "PL": "EU", "PT": "EU", "RO": "EU", "RS": "EU", "RU": "EU",
    "SE": "EU", "SI": "EU", "SK": "EU", "UA": "EU",
    # North America & Caribbean
    "AW": "NA", "CA": "NA", "CR": "NA", "CU": "NA", "DO": "NA", "GT": "NA", "HN": "NA",
    "JM": "NA", "MX": "NA", "NI": "NA", "PA": "NA", "PR": "NA", "SV": "NA", "TT": "NA",
    "US": "NA",
    # Oceania
    "AU": "OC", "NZ": "OC",
    # South America
    "AR": "SA", "BO": "SA", "BR": "SA", "CL": "SA", "CO": "SA", "EC": "SA", "PE": "SA",
    "PY": "SA", "UY": "SA", "VE": "SA",
}

# Nominatim sometimes returns administrative umbrella names for major cities.
CITY_NAME_FIXES = {
    ("Greater London", "GB"): "London",
    ("City of London", "GB"): "London",
    ("City of Edinburgh", "GB"): "Edinburgh",
    ("City of New York", "US"): "New York",
}


def valid_orcid_checksum(orcid: str) -> bool:
    """Validate an ORCID iD against the ISO 7064 11,2 check-digit algorithm."""
    digits = orcid.replace("-", "").upper()
    if len(digits) != 16 or not digits[:15].isdigit():
        return False
    total = 0
    for ch in digits[:15]:
        total = (total + int(ch)) * 2
    remainder = total % 11
    result = (12 - remainder) % 11
    expected = "X" if result == 10 else str(result)
    return digits[15] == expected


def normalise_orcid(raw: str | None) -> str | None:
    """Extract and validate a bare ORCID iD (XXXX-XXXX-XXXX-XXXX), excluding FORRT's org iD.

    Also repairs two common spreadsheet formatting artefacts when the resulting 16-character iD
    passes the ISO 7064 MOD 11-2 checksum: a dropped leading zero (15 digits) and missing hyphens.
    """
    if not raw:
        return None
    text = str(raw).strip()
    if not text or text in ("-", "nan", "NA", "N/A", "None"):
        return None
    match = ORCID_RE.search(text)
    if match:
        candidate = match.group(1).upper()
        if candidate != FORRT_ORG_ORCID and valid_orcid_checksum(candidate):
            return candidate
        return None
    match15 = ORCID_15_RE.search(text)
    if match15:
        candidate = "0" + match15.group(1).upper()
        if candidate != FORRT_ORG_ORCID and valid_orcid_checksum(candidate):
            return candidate
    match16 = ORCID_16_RE.search(text)
    if match16:
        digits = match16.group(1).upper()
        candidate = f"{digits[0:4]}-{digits[4:8]}-{digits[8:12]}-{digits[12:16]}"
        if candidate != FORRT_ORG_ORCID and valid_orcid_checksum(candidate):
            return candidate
    return None


def normalise_name(name: str) -> str:
    """Fold accents, punctuation, and case for cross-sheet person matching."""
    plain = unicodedata.normalize("NFKD", str(name)).encode("ascii", "ignore").decode("ascii").lower()
    return re.sub(r"[^a-z0-9]+", " ", plain).strip()


def canonical_country(country_code: str | None, fallback_name: str | None = None) -> str:
    cc = (country_code or "").strip().upper()
    if cc in COUNTRY_NAMES:
        return COUNTRY_NAMES[cc]
    name = (fallback_name or "").strip()
    if name in COUNTRY_NAME_FIXES:
        return COUNTRY_NAME_FIXES[name]
    return name or cc


def canonical_city(city: str | None, country_code: str | None, raw_input: str | None = None) -> str:
    name = (city or "").strip()
    cc = (country_code or "").strip().upper()
    if (name, cc) in CITY_NAME_FIXES:
        name = CITY_NAME_FIXES[(name, cc)]
    # Nominatim appends " City" to some Chinese/East Asian cities (e.g. "Fuzhou City").
    if raw_input and name.endswith(" City") and not raw_input.strip().lower().endswith("city"):
        trimmed = name[: -len(" City")].strip()
        if trimmed:
            name = trimmed
    return name


def valid_city_string(city: str | None, country_code: str | None = None) -> bool:
    """Return True if an ORCID address.city string looks like a real city rather than a placeholder or state code."""
    if not city:
        return False
    cleaned = city.strip()
    if len(cleaned) <= 1 or cleaned.lower() in BAD_CITY_TOKENS:
        return False
    # Reject bare 2-letter uppercase subnational codes stored in ORCID's city field (e.g. "ON", "NC", "AB", "CA").
    if len(cleaned) == 2 and cleaned.isupper() and (country_code or "").upper() in ("US", "CA", "AU", "BR"):
        return False
    return True


def parse_orcid_date(raw_date: dict | None) -> str | None:
    """Format an ORCID fuzzy date dict as YYYY-MM-DD (defaulting missing month/day to 01)."""
    if not isinstance(raw_date, dict):
        return None
    year_val = (raw_date.get("year") or {}).get("value")
    if not year_val:
        return None
    month_val = (raw_date.get("month") or {}).get("value") or "01"
    day_val = (raw_date.get("day") or {}).get("value") or "01"
    try:
        return f"{int(year_val):04d}-{int(month_val):02d}-{int(day_val):02d}"
    except (TypeError, ValueError):
        return None


def is_current_end_date(end_date: str | None, today: str) -> bool:
    """Treat null end dates and future end dates (e.g. PhD expected 2029) as current."""
    return not end_date or end_date >= today


def extract_orcid_record(data: dict) -> dict:
    """Extract compact employment, education, and country-address summaries from an ORCID v3.0 /record JSON."""
    out: dict = {"employments": [], "educations": [], "addresses": []}
    person = data.get("person") or {}
    for addr in (person.get("addresses") or {}).get("address") or []:
        cc = ((addr.get("country") or {}).get("value") or "").strip().upper()
        if cc and cc not in out["addresses"]:
            out["addresses"].append(cc)

    activities = data.get("activities-summary") or {}
    for section, summary_key in (("employments", "employment-summary"), ("educations", "education-summary")):
        for group in (activities.get(section) or {}).get("affiliation-group") or []:
            for wrap in group.get("summaries") or []:
                summary = wrap.get(summary_key)
                if not isinstance(summary, dict):
                    continue
                org = summary.get("organization") or {}
                addr = org.get("address") or {}
                dis = org.get("disambiguated-organization") or {}
                out[section].append({
                    "org": (org.get("name") or "").strip(),
                    "city": (addr.get("city") or "").strip(),
                    "region": (addr.get("region") or "").strip(),
                    "country": (addr.get("country") or "").strip().upper(),
                    "dis_id": (dis.get("disambiguated-organization-identifier") or "").strip(),
                    "dis_src": (dis.get("disambiguation-source") or "").strip().upper(),
                    "start": parse_orcid_date(summary.get("start-date")),
                    "end": parse_orcid_date(summary.get("end-date")),
                })
    return out


def pick_best_orcid_entry(rec: dict, oa_author: dict | None, today: str) -> tuple[dict | None, str | None]:
    """Select the single most representative ORCID employment or education entry.

    Priority:
      1. Current employment (no end date, or end date >= today)
      2. Current education (no end date, or end date >= today)
      3. Most recent past employment or education
    Within current entries, prefers the latest start date; for undated ties, uses OpenAlex's
    last_known_institutions as a tiebreaker before ROR/city completeness.
    """
    lkis = (oa_author or {}).get("last_known_institutions") or []
    oa_rors = {inst.get("ror") for inst in lkis if inst.get("ror")}
    oa_countries = {(inst.get("country_code") or "").upper() for inst in lkis if inst.get("country_code")}

    def rank(items: list[dict]) -> list[dict]:
        def key(item: dict) -> tuple:
            current = 1 if is_current_end_date(item.get("end"), today) else 0
            end = "9999-99-99" if current else (item.get("end") or "0000-00-00")
            start = item.get("start") or "0000-00-00"
            dis_id = item.get("dis_id") or ""
            ror_match = 1 if dis_id in oa_rors else 0
            country_match = 1 if (item.get("country") or "").upper() in oa_countries else 0
            has_ror = 1 if item.get("dis_src") == "ROR" and dis_id else 0
            has_city = 1 if valid_city_string(item.get("city"), item.get("country")) else 0
            return (current, end, start, ror_match, country_match, has_ror, has_city)

        return sorted(items, key=key, reverse=True)

    emps = [x for x in rec.get("employments", []) if x.get("country") or x.get("org")]
    edus = [x for x in rec.get("educations", []) if x.get("country") or x.get("org")]

    cur_emps = rank([x for x in emps if is_current_end_date(x.get("end"), today)])
    if cur_emps:
        return cur_emps[0], "orcid_current_employment"

    cur_edus = rank([x for x in edus if is_current_end_date(x.get("end"), today)])
    if cur_edus:
        return cur_edus[0], "orcid_current_education"

    past = rank([x for x in emps + edus if not is_current_end_date(x.get("end"), today)])
    if past:
        return past[0], "orcid_past"

    return None, None


def merge_openalex_authors(records: list[dict]) -> dict | None:
    """Merge duplicate OpenAlex author profiles sharing an ORCID, preserving all recent affiliations."""
    if not records:
        return None
    ordered = sorted(records, key=lambda r: r.get("works_count") or 0, reverse=True)
    lkis: list[dict] = []
    seen_lki: set[str] = set()
    aff_years: dict[str, set[int]] = defaultdict(set)
    aff_inst: dict[str, dict] = {}
    for rec in ordered:
        for inst in rec.get("last_known_institutions") or []:
            iid = inst.get("id") or inst.get("ror") or inst.get("display_name")
            if iid and iid not in seen_lki:
                seen_lki.add(iid)
                lkis.append(inst)
        for aff in rec.get("affiliations") or []:
            inst = aff.get("institution") or {}
            iid = inst.get("id") or inst.get("ror")
            if iid:
                aff_inst.setdefault(iid, inst)
                for yr in aff.get("years") or []:
                    if isinstance(yr, int):
                        aff_years[iid].add(yr)
    merged_affs = [
        {"institution": aff_inst[iid], "years": sorted(yrs, reverse=True)}
        for iid, yrs in aff_years.items()
    ]
    return {
        "last_known_institutions": lkis,
        "affiliations": merged_affs,
    }


def pick_best_openalex_institution(
    oa_author: dict | None, preferred_countries: list[str] | None = None
) -> tuple[dict | None, int | None]:
    """Choose the best OpenAlex institution, preferring ORCID country hints, recency, and multi-year history."""
    if not oa_author:
        return None, None
    years_by_id: dict[str, list[int]] = {}
    for aff in oa_author.get("affiliations") or []:
        inst = aff.get("institution") or {}
        iid = inst.get("id") or inst.get("ror")
        if iid:
            years_by_id[iid] = aff.get("years") or []

    candidates = list(oa_author.get("last_known_institutions") or [])
    if not candidates:
        candidates = [
            aff["institution"] for aff in (oa_author.get("affiliations") or []) if aff.get("institution")
        ]
    if not candidates:
        return None, None

    pref = {c.strip().upper() for c in (preferred_countries or []) if c}

    def score(inst: dict) -> tuple:
        iid = inst.get("id") or inst.get("ror") or ""
        yrs = years_by_id.get(iid) or []
        max_y = max(yrs) if yrs else 0
        n_yrs = len(yrs)
        cc = (inst.get("country_code") or "").upper()
        matches_pref = 1 if (pref and cc in pref) else 0
        has_ror = 1 if inst.get("ror") else 0
        return (matches_pref, max_y, n_yrs, has_ror)

    best = max(candidates, key=score)
    best_id = best.get("id") or best.get("ror") or ""
    best_yrs = years_by_id.get(best_id) or []
    return best, (max(best_yrs) if best_yrs else None)


def fetch_json(url: str, headers: dict | None = None, timeout: int = 25) -> dict | list:
    req_headers = {"User-Agent": USER_AGENT}
    if headers:
        req_headers.update(headers)
    req = urllib.request.Request(url, headers=req_headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_csv_rows(url: str, timeout: int = 20) -> list[dict]:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        text = resp.read().decode("utf-8-sig", errors="replace")
    return list(csv.DictReader(io.StringIO(text)))


def collect_contributors(
    contributors_csv: Path,
    authors_dir: Path,
    offline: bool = False,
    sheet_snapshots: dict | None = None,
) -> tuple[dict, bool]:
    """Collect unique contributor ORCIDs and total contributor counts across all repo & sheet sources.

    When a remote Google Sheet is unavailable (or in --offline mode), falls back to the last
    successful sheet snapshot stored in cache so supplemental leads and steering-committee
    ORCIDs are never dropped during transient outages or offline rebuilds.
    Returns (contributors_dict, snapshots_updated).
    """
    orcids: set[str] = set()
    name_to_orcid: dict[str, str] = {}
    people_without_orcid: set[str] = set()
    source_counts: Counter = Counter()
    snapshots = sheet_snapshots if isinstance(sheet_snapshots, dict) else {}
    snapshots_updated = False

    def register(name: str, raw_orcid: str | None, source_tag: str) -> None:
        nk = normalise_name(name)
        orcid = normalise_orcid(raw_orcid)
        if orcid:
            if orcid not in orcids:
                source_counts[source_tag] += 1
            orcids.add(orcid)
            if nk:
                name_to_orcid[nk] = orcid
        elif nk:
            people_without_orcid.add(nk)

    # 1. Local Tenzing contributor cache (always available, refreshed daily by tenzing.py).
    if contributors_csv.is_file():
        with contributors_csv.open(encoding="utf-8", newline="") as handle:
            for row in csv.DictReader(handle):
                first = (row.get("First name") or "").strip()
                surname = (row.get("Surname") or "").strip().rstrip("*")
                if first.upper() == "FORRT" and surname.upper() == "FORRT":
                    continue
                if normalise_orcid(row.get("ORCID iD")) is None and (row.get("ORCID iD") or "").strip().endswith(FORRT_ORG_ORCID):
                    continue
                register(f"{first} {surname}".strip(), row.get("ORCID iD"), "contributors_cache")

    def apply_sheet_fallback(key: str) -> None:
        snap = snapshots.get(key)
        if not isinstance(snap, dict):
            return
        for raw_orcid in snap.get("orcids") or []:
            register("", raw_orcid, key)
        for nk in snap.get("matched_names") or []:
            if isinstance(nk, str) and nk:
                name_to_orcid.setdefault(nk, "cached")
        for nk in snap.get("unmatched_names") or []:
            if isinstance(nk, str) and nk:
                people_without_orcid.add(nk)

    # 2. Published FORRT Lead Tenzing sheet (falls back to cached snapshot when offline/unreachable).
    extra_loaded = False
    if not offline:
        try:
            sheet_orcids: set[str] = set()
            sheet_matched: set[str] = set()
            sheet_unmatched: set[str] = set()
            for row in fetch_csv_rows(EXTRA_ROLES_URL):
                first = (row.get("First name") or "").strip()
                surname = (row.get("Surname") or "").strip().rstrip("*")
                if first.upper() == "FORRT" and surname.upper() == "FORRT":
                    continue
                full = f"{first} {surname}".strip()
                nk = normalise_name(full)
                oid = normalise_orcid(row.get("ORCID"))
                if oid:
                    sheet_orcids.add(oid)
                    if nk:
                        sheet_matched.add(nk)
                elif nk:
                    sheet_unmatched.add(nk)
                register(full, row.get("ORCID"), "extra_roles")
            snapshots["extra_roles"] = {
                "orcids": sorted(sheet_orcids),
                "matched_names": sorted(sheet_matched),
                "unmatched_names": sorted(sheet_unmatched - sheet_matched),
            }
            snapshots_updated = True
            extra_loaded = True
        except Exception as exc:
            print(f"Warning: could not fetch FORRT Lead Tenzing sheet ({exc}); using cached snapshot.", file=sys.stderr)
    if not extra_loaded:
        apply_sheet_fallback("extra_roles")

    # 3. Published Steering Committee personal details sheet (falls back to cached snapshot).
    sc_loaded = False
    if not offline:
        try:
            sheet_orcids = set()
            sheet_matched = set()
            sheet_unmatched = set()
            for row in fetch_csv_rows(SC_PERSONAL_CSV_URL):
                raw_name = (row.get("Full Name (incl academic title)") or "").strip()
                cleaned = re.sub(r"\([^)]*\)", " ", raw_name).split(",")[0]
                cleaned = re.sub(r"^(Dr|Prof)\.?\s+", "", cleaned.strip(), flags=re.I)
                nk = normalise_name(cleaned)
                oid = normalise_orcid(row.get("ORCiD"))
                if oid:
                    sheet_orcids.add(oid)
                    if nk:
                        sheet_matched.add(nk)
                elif nk:
                    sheet_unmatched.add(nk)
                register(cleaned.strip(), row.get("ORCiD"), "steering_committee")
            snapshots["steering_committee"] = {
                "orcids": sorted(sheet_orcids),
                "matched_names": sorted(sheet_matched),
                "unmatched_names": sorted(sheet_unmatched - sheet_matched),
            }
            snapshots_updated = True
            sc_loaded = True
        except Exception as exc:
            print(f"Warning: could not fetch Steering Committee sheet ({exc}); using cached snapshot.", file=sys.stderr)
    if not sc_loaded:
        apply_sheet_fallback("steering_committee")

    # 4. Local author profiles under content/authors/*/_index.md.
    if authors_dir.is_dir():
        for md in sorted(authors_dir.glob("*/_index.md")):
            if md.parent.name == "forrt":
                continue
            text = md.read_text(encoding="utf-8", errors="replace")
            m_name = re.search(r'^name:\s*["\']?([^"\'\n]+)', text, re.M)
            name = m_name.group(1).strip() if m_name else md.parent.name.replace("-", " ")
            for match in ORCID_RE.findall(text):
                orcid = normalise_orcid(match)
                if orcid:
                    register(name, orcid, "authors")

    unmatched_without_orcid = {nk for nk in people_without_orcid if nk not in name_to_orcid}
    return {
        "orcids": sorted(orcids),
        "contributors_with_orcid": len(orcids),
        "contributors_without_orcid": len(unmatched_without_orcid),
        "total_contributors": len(orcids) + len(unmatched_without_orcid),
        "source_counts": dict(source_counts),
    }, snapshots_updated


def fetch_one_orcid(orcid: str) -> tuple[str, dict | None, str]:
    """Fetch one ORCID Public API v3.0 /record. Returns (orcid, extracted_or_none, status)."""
    url = f"https://pub.orcid.org/v3.0/{orcid}/record"
    for attempt in range(3):
        try:
            data = fetch_json(url, headers={"Accept": "application/json"}, timeout=20)
            if isinstance(data, dict):
                return orcid, extract_orcid_record(data), "ok"
            return orcid, None, "error"
        except urllib.error.HTTPError as exc:
            if exc.code in (404, 409, 410):
                return orcid, {"employments": [], "educations": [], "addresses": []}, f"http_{exc.code}"
            time.sleep(1.5 * (attempt + 1))
        except Exception:
            if attempt == 2:
                return orcid, None, "error"
            time.sleep(1.5 * (attempt + 1))
    return orcid, None, "error"


def fetch_openalex_authors_batch(orcids: list[str]) -> tuple[dict[str, dict], bool]:
    """Batch-fetch OpenAlex author profiles with per-page=200 and full pagination.

    Returns (orcid -> merged_author_dict, had_errors).
    """
    grouped: dict[str, list[dict]] = defaultdict(list)
    had_errors = False
    for i in range(0, len(orcids), OPENALEX_BATCH):
        batch = orcids[i : i + OPENALEX_BATCH]
        flt = "|".join(f"https://orcid.org/{o}" for o in batch)
        page = 1
        while True:
            url = (
                "https://api.openalex.org/authors?"
                f"filter=orcid:{urllib.parse.quote(flt, safe=':|/')}"
                f"&per-page=200&page={page}"
                "&select=id,orcid,works_count,last_known_institutions,affiliations"
                f"&mailto={urllib.parse.quote(MAILTO)}"
            )
            try:
                data = fetch_json(url, timeout=25)
            except Exception as exc:
                print(f"Warning: OpenAlex authors batch {i} page {page} failed: {exc}", file=sys.stderr)
                had_errors = True
                break
            results = data.get("results") or []
            for author in results:
                orcid = normalise_orcid(author.get("orcid"))
                if orcid:
                    grouped[orcid].append(author)
            meta_count = (data.get("meta") or {}).get("count") or 0
            if page * 200 >= meta_count or not results:
                break
            page += 1
            time.sleep(0.1)
        time.sleep(0.1)
    merged = {o: merge_openalex_authors(recs) for o, recs in grouped.items()}
    return {o: v for o, v in merged.items() if v}, had_errors


def ror_org_to_geo(item: dict) -> dict | None:
    locs = item.get("locations") or []
    if not locs:
        return None
    gd = locs[0].get("geonames_details") or {}
    if gd.get("lat") is None or gd.get("lng") is None or not gd.get("name"):
        return None
    cc = (gd.get("country_code") or "").strip().upper()
    city = canonical_city(gd["name"], cc)
    return {
        "city": city,
        "country": canonical_country(cc, gd.get("country_name")),
        "country_code": cc,
        "lat": round(float(gd["lat"]), 5),
        "lon": round(float(gd["lng"]), 5),
    }


def resolve_rors(rors: set[str], geo_cache: dict) -> None:
    """Resolve uncached ROR URLs via batched OpenAlex /institutions, with ROR API v2 fallback."""
    missing = [r for r in sorted(rors) if r not in geo_cache["ror"]]
    if not missing:
        return
    for i in range(0, len(missing), OPENALEX_INST_BATCH):
        batch = missing[i : i + OPENALEX_INST_BATCH]
        flt = "|".join(batch)
        url = (
            "https://api.openalex.org/institutions?"
            f"filter=ror:{urllib.parse.quote(flt, safe=':|/.')}"
            f"&per-page={len(batch)}"
            "&select=id,ror,country_code,geo"
            f"&mailto={urllib.parse.quote(MAILTO)}"
        )
        try:
            data = fetch_json(url, timeout=25)
            for inst in data.get("results") or []:
                ror = inst.get("ror")
                geo = inst.get("geo") or {}
                if ror and geo.get("latitude") is not None and geo.get("longitude") is not None and geo.get("city"):
                    cc = (geo.get("country_code") or inst.get("country_code") or "").strip().upper()
                    geo_cache["ror"][ror] = {
                        "city": canonical_city(geo["city"], cc),
                        "country": canonical_country(cc, geo.get("country")),
                        "country_code": cc,
                        "lat": round(float(geo["latitude"]), 5),
                        "lon": round(float(geo["longitude"]), 5),
                    }
        except Exception as exc:
            print(f"Warning: OpenAlex institutions batch failed: {exc}", file=sys.stderr)
        time.sleep(0.1)

    still_missing = [r for r in missing if r not in geo_cache["ror"]]
    for ror in still_missing:
        ror_id = ror.rstrip("/").split("/")[-1]
        try:
            data = fetch_json(f"https://api.ror.org/v2/organizations/{urllib.parse.quote(ror_id)}", timeout=20)
            if isinstance(data, dict):
                geo = ror_org_to_geo(data)
                if geo:
                    geo_cache["ror"][ror] = geo
        except Exception as exc:
            print(f"Warning: ROR v2 lookup failed for {ror}: {exc}", file=sys.stderr)
        time.sleep(0.05)


def resolve_grids(grids: set[str], geo_cache: dict) -> None:
    for grid in sorted(grids):
        if grid in geo_cache["grid"]:
            continue
        try:
            data = fetch_json(f"https://api.ror.org/v2/organizations?query={urllib.parse.quote(grid)}", timeout=20)
            items = data.get("items") or [] if isinstance(data, dict) else []
            matched = None
            for item in items:
                for eid in item.get("external_ids") or []:
                    if eid.get("type") == "grid" and grid in (eid.get("all") or []):
                        matched = ror_org_to_geo(item)
                        break
                if matched:
                    break
            if not matched and items:
                matched = ror_org_to_geo(items[0])
            geo_cache["grid"][grid] = matched
        except Exception as exc:
            print(f"Warning: ROR GRID lookup failed for {grid}: {exc}", file=sys.stderr)
        time.sleep(0.05)


def resolve_fundrefs(fundrefs: set[str], geo_cache: dict) -> None:
    for fref in sorted(fundrefs):
        if fref in geo_cache["fundref"]:
            continue
        fid = fref.rstrip("/").split("/")[-1]
        try:
            data = fetch_json(f"https://api.ror.org/v2/organizations?query={urllib.parse.quote(fid)}", timeout=20)
            items = data.get("items") or [] if isinstance(data, dict) else []
            matched = None
            for item in items:
                for eid in item.get("external_ids") or []:
                    if eid.get("type") == "fundref" and fid in (eid.get("all") or []):
                        matched = ror_org_to_geo(item)
                        break
                if matched:
                    break
            geo_cache["fundref"][fref] = matched
        except Exception as exc:
            print(f"Warning: ROR FundRef lookup failed for {fref}: {exc}", file=sys.stderr)
        time.sleep(0.05)


def resolve_affiliations(affs: dict[str, tuple[str, str]], geo_cache: dict) -> None:
    """Resolve Ringgold/unlinked ORCID organisation names via ROR v2 affiliation matching.

    Accepts a match only when ROR marks it `chosen: true` AND its country_code matches ORCID's country.
    """
    for key, (org, cc) in sorted(affs.items()):
        if key in geo_cache["aff"]:
            continue
        try:
            url = f"https://api.ror.org/v2/organizations?affiliation={urllib.parse.quote(org)}"
            data = fetch_json(url, timeout=20)
            items = data.get("items") or [] if isinstance(data, dict) else []
            matched = None
            for item in items:
                if item.get("chosen"):
                    geo = ror_org_to_geo(item.get("organization") or {})
                    if geo and geo["country_code"] == cc:
                        matched = geo
                        break
            geo_cache["aff"][key] = matched
        except Exception as exc:
            print(f"Warning: ROR affiliation lookup failed for {key}: {exc}", file=sys.stderr)
        time.sleep(0.05)


def build_known_city_index(geo_cache: dict) -> dict[tuple[str, str], dict]:
    """Index already-resolved GeoNames/ROR cities by (casefolded city, country_code)."""
    index: dict[tuple[str, str], dict] = {}
    for bucket in ("ror", "grid", "fundref", "aff"):
        for geo in geo_cache.get(bucket, {}).values():
            if not isinstance(geo, dict) or not geo.get("city") or not geo.get("country_code"):
                continue
            key = (geo["city"].strip().casefold(), geo["country_code"].strip().upper())
            index.setdefault(key, geo)
    return index


def resolve_nominatim_cities(cities: dict[str, tuple[str, str, str]], geo_cache: dict) -> set[str]:
    """Geocode remaining free-text ORCID cities politely via OpenStreetMap Nominatim (1 req/s).

    Returns the set of city keys that failed due to transient network/HTTP errors (left uncached
    so prior contributor cache entries are preserved and retried on the next run).
    """
    transient_failures: set[str] = set()
    for ck, (city, region, cc) in sorted(cities.items()):
        if ck in geo_cache["city"]:
            continue
        params = {
            "city": city,
            "countrycodes": cc.lower(),
            "format": "jsonv2",
            "addressdetails": "1",
            "limit": "1",
            "accept-language": "en",
        }
        if region:
            params["state"] = region
        try:
            url = "https://nominatim.openstreetmap.org/search?" + urllib.parse.urlencode(params)
            res = fetch_json(url, timeout=20)
            if not res and region:
                params.pop("state")
                url = "https://nominatim.openstreetmap.org/search?" + urllib.parse.urlencode(params)
                time.sleep(1.05)
                res = fetch_json(url, timeout=20)
            if not res:
                q_params = {
                    "q": f"{city}, {cc}",
                    "countrycodes": cc.lower(),
                    "format": "jsonv2",
                    "addressdetails": "1",
                    "limit": "1",
                    "accept-language": "en",
                }
                url = "https://nominatim.openstreetmap.org/search?" + urllib.parse.urlencode(q_params)
                time.sleep(1.05)
                res = fetch_json(url, timeout=20)
            if isinstance(res, list) and res:
                top = res[0]
                addr = top.get("address") or {}
                res_cc = (addr.get("country_code") or cc).strip().upper()
                if res_cc == cc:
                    raw_city = (
                        addr.get("city")
                        or addr.get("town")
                        or addr.get("municipality")
                        or addr.get("village")
                        or top.get("name")
                        or city
                    )
                    geo_cache["city"][ck] = {
                        "city": canonical_city(raw_city, cc, raw_input=city),
                        "country": canonical_country(cc, addr.get("country")),
                        "country_code": cc,
                        "lat": round(float(top["lat"]), 5),
                        "lon": round(float(top["lon"]), 5),
                    }
                else:
                    geo_cache["city"][ck] = None
            else:
                geo_cache["city"][ck] = None
        except Exception as exc:
            print(f"Warning: Nominatim lookup failed for {ck}: {exc}", file=sys.stderr)
            transient_failures.add(ck)
        time.sleep(1.05)
    return transient_failures


def is_fresh(entry: dict | None, cutoff: date) -> bool:
    if not isinstance(entry, dict) or entry.get("status") == "error":
        return False
    checked = entry.get("checked")
    if not isinstance(checked, str):
        return False
    try:
        return date.fromisoformat(checked) >= cutoff
    except ValueError:
        return False


def load_cache(path: Path) -> dict:
    empty = {
        "version": CACHE_VERSION,
        "orcids": {},
        "geo": {"ror": {}, "grid": {}, "fundref": {}, "aff": {}, "city": {}},
        "sheet_snapshots": {},
    }
    if not path.is_file():
        return empty
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return empty
    if not isinstance(data, dict):
        return empty
    orcids = data.get("orcids") if isinstance(data.get("orcids"), dict) else {}
    geo_raw = data.get("geo") if isinstance(data.get("geo"), dict) else {}
    geo = {k: (geo_raw.get(k) if isinstance(geo_raw.get(k), dict) else {}) for k in empty["geo"]}
    sheets = data.get("sheet_snapshots") if isinstance(data.get("sheet_snapshots"), dict) else {}
    return {"version": CACHE_VERSION, "orcids": orcids, "geo": geo, "sheet_snapshots": sheets}


def atomic_write_json(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=path.name + ".", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(payload, handle, indent=2, ensure_ascii=False, sort_keys=False)
            handle.write("\n")
        os.replace(tmp_name, path)
    except Exception:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


def has_usable_cached_record(entry: dict | None) -> bool:
    """Return True if an ORCID cache record holds a usable non-error resolution."""
    return isinstance(entry, dict) and entry.get("status") in ("city", "country_only", "unresolved")


def has_valid_existing_output(path: Path) -> bool:
    """Return True if an existing community_map.json on disk parses and contains at least one city."""
    if not path.is_file():
        return False
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return False
    return isinstance(data, dict) and isinstance(data.get("cities"), list) and len(data["cities"]) > 0


def matching_openalex_geo(oa_inst: dict | None, expected_country: str | None, geo_cache: dict) -> dict | None:
    """Return OpenAlex ROR geo only when it agrees with the ORCID affiliation's country (if set)."""
    oa_ror = (oa_inst or {}).get("ror")
    if not oa_ror:
        return None
    geo = geo_cache["ror"].get(oa_ror)
    if not isinstance(geo, dict):
        return None
    expected = (expected_country or "").strip().upper()
    if expected and (geo.get("country_code") or "").strip().upper() != expected:
        return None
    return geo


def refresh_stale_orcids(
    orcids: list[str],
    cache: dict,
    today: str,
    cutoff: date,
    refresh_all: bool,
    workers: int,
) -> tuple[int, int]:
    """Query ORCID + OpenAlex + ROR + Nominatim for any ORCID missing or older than cutoff.

    Returns (updated_count, unbacked_failures), where unbacked_failures counts stale/new ORCIDs
    that failed transiently without a usable prior cached record to fall back on.
    """
    stale = [o for o in orcids if refresh_all or not is_fresh(cache["orcids"].get(o), cutoff)]
    if not stale:
        print(f"All {len(orcids)} ORCIDs are fresh in cache.")
        return 0, 0

    print(f"Refreshing {len(stale)} of {len(orcids)} ORCIDs...")
    oa_authors, _ = fetch_openalex_authors_batch(stale)

    orcid_records: dict[str, dict] = {}
    orcid_failed: set[str] = set()
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, workers)) as executor:
        for done, (orcid, rec, status) in enumerate(executor.map(fetch_one_orcid, stale), 1):
            if rec is None:
                orcid_failed.add(orcid)
            else:
                orcid_records[orcid] = rec
            if done % 100 == 0 or done == len(stale):
                print(f"  ORCID fetched {done}/{len(stale)}")

    # Decide the primary affiliation for each stale ORCID and collect institution IDs to geocode.
    picks: dict[str, dict] = {}
    rors_needed: set[str] = set()
    grids_needed: set[str] = set()
    fundrefs_needed: set[str] = set()
    affs_needed: dict[str, tuple[str, str]] = {}
    unbacked_failures = 0

    for orcid in stale:
        if orcid in orcid_failed:
            # Keep any usable prior cached entry on transient ORCID errors; track unbacked misses.
            if not has_usable_cached_record(cache["orcids"].get(orcid)):
                unbacked_failures += 1
            continue

        rec = orcid_records[orcid]
        oa = oa_authors.get(orcid)
        addrs = rec.get("addresses") or []
        o_entry, o_kind = pick_best_orcid_entry(rec, oa, today)
        oa_inst, oa_year = pick_best_openalex_institution(oa, preferred_countries=addrs)

        if o_kind in ("orcid_current_employment", "orcid_current_education"):
            picks[orcid] = {"kind": o_kind, "orcid": o_entry, "oa_inst": oa_inst, "addrs": addrs}
        elif oa_inst and (
            o_kind != "orcid_past"
            or (oa_year is not None and oa_year >= int((o_entry.get("end") or "0000")[:4]))
        ):
            picks[orcid] = {"kind": "openalex", "oa_inst": oa_inst, "orcid": o_entry, "addrs": addrs}
        elif o_kind == "orcid_past":
            picks[orcid] = {"kind": "orcid_past", "orcid": o_entry, "oa_inst": oa_inst, "addrs": addrs}
        elif addrs:
            picks[orcid] = {"kind": "orcid_address", "country_code": addrs[0]}
        else:
            picks[orcid] = {"kind": "unresolved"}

        p = picks[orcid]
        entry = p.get("orcid")
        if entry:
            src, did = entry.get("dis_src"), entry.get("dis_id")
            if src == "ROR" and did:
                rors_needed.add(did)
            elif src == "GRID" and did:
                grids_needed.add(did)
            elif src == "FUNDREF" and did:
                fundrefs_needed.add(did)
            elif entry.get("org") and entry.get("country"):
                aff_key = f"{entry['org']}|{entry['country']}"
                affs_needed[aff_key] = (entry["org"], entry["country"])
        if p.get("oa_inst") and p["oa_inst"].get("ror"):
            rors_needed.add(p["oa_inst"]["ror"])

    geo_cache = cache["geo"]
    resolve_rors(rors_needed, geo_cache)
    resolve_grids(grids_needed, geo_cache)
    resolve_fundrefs(fundrefs_needed, geo_cache)
    resolve_affiliations(affs_needed, geo_cache)
    known_cities = build_known_city_index(geo_cache)

    # Second pass: resolve geo for each pick, queueing only genuinely unindexed free-text cities for Nominatim.
    pending_nominatim: dict[str, tuple[str, str, str]] = {}
    provisional: dict[str, dict] = {}

    def lookup_orcid_geo(entry: dict) -> dict | None:
        src, did = entry.get("dis_src"), entry.get("dis_id")
        if src == "ROR" and did and geo_cache["ror"].get(did):
            return geo_cache["ror"][did]
        if src == "GRID" and did and geo_cache["grid"].get(did):
            return geo_cache["grid"][did]
        if src == "FUNDREF" and did and geo_cache["fundref"].get(did):
            return geo_cache["fundref"][did]
        if entry.get("org") and entry.get("country"):
            aff_key = f"{entry['org']}|{entry['country']}"
            if geo_cache["aff"].get(aff_key):
                return geo_cache["aff"][aff_key]
        if valid_city_string(entry.get("city"), entry.get("country")) and entry.get("country"):
            known = known_cities.get((entry["city"].strip().casefold(), entry["country"].strip().upper()))
            if known:
                return known
        return None

    for orcid, p in picks.items():
        kind = p["kind"]
        if kind in ("orcid_current_employment", "orcid_current_education", "orcid_past"):
            entry = p["orcid"]
            geo = lookup_orcid_geo(entry)
            if geo:
                provisional[orcid] = {"status": "city", "source": kind, **geo}
                continue
            if valid_city_string(entry.get("city"), entry.get("country")) and entry.get("country"):
                ck = f"{entry['city'].strip()}|{entry.get('region', '').strip()}|{entry['country']}"
                pending_nominatim[ck] = (entry["city"].strip(), entry.get("region", "").strip(), entry["country"])
                provisional[orcid] = {"pending_city": ck, "source": kind, "entry": entry, "oa_inst": p.get("oa_inst")}
                continue
            # Bogus/missing city in ORCID entry: fall back to OpenAlex institution only when country matches.
            oa_geo = matching_openalex_geo(p.get("oa_inst"), entry.get("country"), geo_cache)
            if oa_geo:
                provisional[orcid] = {"status": "city", "source": "openalex", **oa_geo}
                continue
            if entry.get("country"):
                cc = entry["country"]
                provisional[orcid] = {
                    "status": "country_only",
                    "source": kind,
                    "country": canonical_country(cc),
                    "country_code": cc,
                }
                continue
            provisional[orcid] = {"status": "unresolved", "source": "none"}
        elif kind == "openalex":
            oa_ror = (p.get("oa_inst") or {}).get("ror")
            geo = geo_cache["ror"].get(oa_ror) if oa_ror else None
            if geo:
                provisional[orcid] = {"status": "city", "source": "openalex", **geo}
            elif (p.get("oa_inst") or {}).get("country_code"):
                cc = p["oa_inst"]["country_code"].upper()
                provisional[orcid] = {
                    "status": "country_only",
                    "source": "openalex",
                    "country": canonical_country(cc),
                    "country_code": cc,
                }
            else:
                provisional[orcid] = {"status": "unresolved", "source": "none"}
        elif kind == "orcid_address":
            cc = p["country_code"]
            provisional[orcid] = {
                "status": "country_only",
                "source": "orcid_address",
                "country": canonical_country(cc),
                "country_code": cc,
            }
        else:
            provisional[orcid] = {"status": "unresolved", "source": "none"}

    nominatim_failed: set[str] = set()
    if pending_nominatim:
        print(f"Geocoding {len(pending_nominatim)} free-text cities via Nominatim...")
        nominatim_failed = resolve_nominatim_cities(pending_nominatim, geo_cache)

    updated = 0
    for orcid, item in provisional.items():
        if "pending_city" in item:
            ck = item["pending_city"]
            geo = geo_cache["city"].get(ck)
            if geo:
                rec_out = {"status": "city", "source": item["source"], **geo}
            else:
                oa_geo = matching_openalex_geo(item.get("oa_inst"), item["entry"].get("country"), geo_cache)
                if oa_geo:
                    rec_out = {"status": "city", "source": "openalex", **oa_geo}
                elif ck in nominatim_failed:
                    # Transient Nominatim error: preserve any existing cached resolution rather than downgrading.
                    if not has_usable_cached_record(cache["orcids"].get(orcid)):
                        unbacked_failures += 1
                    continue
                else:
                    cc = item["entry"]["country"]
                    rec_out = {
                        "status": "country_only",
                        "source": item["source"],
                        "country": canonical_country(cc),
                        "country_code": cc,
                    }
        else:
            rec_out = item
        rec_out["checked"] = today
        cache["orcids"][orcid] = rec_out
        updated += 1
    return updated, unbacked_failures


def build_map_payload(contributors: dict, cache: dict, today: str) -> dict:
    """Aggregate cached ORCID resolutions into the compact data/community_map.json structure."""
    city_buckets: dict[tuple[str, str], list[dict]] = defaultdict(list)
    country_only_counts: Counter = Counter()
    all_country_counts: Counter = Counter()
    source_breakdown: Counter = Counter()
    unresolved_count = 0

    for orcid in contributors["orcids"]:
        rec = cache["orcids"].get(orcid)
        if not isinstance(rec, dict) or rec.get("status") in (None, "unresolved", "error"):
            unresolved_count += 1
            continue
        status = rec.get("status")
        if status == "city" and rec.get("city") and rec.get("country_code") and rec.get("lat") is not None and rec.get("lon") is not None:
            cc = rec["country_code"].strip().upper()
            city = canonical_city(rec["city"], cc)
            country = canonical_country(cc, rec.get("country"))
            city_buckets[(city, cc)].append({
                "city": city,
                "country": country,
                "country_code": cc,
                "lat": float(rec["lat"]),
                "lon": float(rec["lon"]),
            })
            all_country_counts[(cc, country)] += 1
            src = rec.get("source") or "other"
            if src in ("orcid_current_employment", "orcid_current_education"):
                source_breakdown["orcid_current"] += 1
            elif src == "openalex":
                source_breakdown["openalex"] += 1
            elif src == "orcid_past":
                source_breakdown["orcid_past"] += 1
            else:
                source_breakdown["other"] += 1
        elif status == "country_only" and rec.get("country_code"):
            cc = rec["country_code"].strip().upper()
            country = canonical_country(cc, rec.get("country"))
            country_only_counts[(cc, country)] += 1
            all_country_counts[(cc, country)] += 1
        else:
            unresolved_count += 1

    cities = []
    for (city, cc), rows in city_buckets.items():
        lat = round(sum(r["lat"] for r in rows) / len(rows), 5)
        lon = round(sum(r["lon"] for r in rows) / len(rows), 5)
        country = rows[0]["country"]
        cities.append({
            "city": city,
            "country": country,
            "country_code": cc,
            "label": f"{city}, {country}",
            "count": len(rows),
            "lat": lat,
            "lon": lon,
        })
    cities.sort(key=lambda c: (-c["count"], c["city"].casefold(), c["country"].casefold()))

    country_only = [
        {"country": country, "country_code": cc, "count": count}
        for (cc, country), count in sorted(country_only_counts.items(), key=lambda item: (-item[1], item[0][1].casefold()))
    ]

    city_mapped = sum(c["count"] for c in cities)
    country_only_total = sum(country_only_counts.values())
    total_contributors = contributors["total_contributors"]
    with_orcid = contributors["contributors_with_orcid"]
    continents = {
        COUNTRY_CONTINENTS[cc]
        for (cc, _) in all_country_counts
        if cc in COUNTRY_CONTINENTS
    }

    return {
        "updated_at": today,
        "summary": {
            "total_contributors": total_contributors,
            "contributors_with_orcid": with_orcid,
            "mapped_contributors": city_mapped,
            "country_only_contributors": country_only_total,
            "unresolved_orcid_contributors": unresolved_count,
            "coverage_pct": round((city_mapped / total_contributors) * 100) if total_contributors else 0,
            "orcid_coverage_pct": round((city_mapped / with_orcid) * 100) if with_orcid else 0,
            "cities": len(cities),
            "countries": len(all_country_counts),
            "city_countries": len({c["country_code"] for c in cities}),
            "continents": len(continents),
            "sources": {
                "orcid_current": source_breakdown["orcid_current"],
                "openalex": source_breakdown["openalex"],
                "orcid_past": source_breakdown["orcid_past"],
            },
        },
        "cities": cities,
        "country_only": country_only,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--cache", type=Path, default=DEFAULT_CACHE)
    parser.add_argument("--contributors-cache", type=Path, default=DEFAULT_CONTRIBUTORS_CSV)
    parser.add_argument("--authors-dir", type=Path, default=DEFAULT_AUTHORS_DIR)
    parser.add_argument("--max-age-days", type=int, default=90)
    parser.add_argument("--refresh", action="store_true", help="Re-query every ORCID regardless of cache age")
    parser.add_argument("--offline", action="store_true", help="Build from local files and existing cache without network calls")
    parser.add_argument("--strict", action="store_true", help="Exit non-zero if any unbacked ORCID fails transiently")
    parser.add_argument("--workers", type=int, default=8)
    args = parser.parse_args(argv)

    today_date = date.today()
    today = today_date.isoformat()
    cutoff = today_date - timedelta(days=max(0, args.max_age_days))

    cache = load_cache(args.cache)
    contributors, snapshots_updated = collect_contributors(
        args.contributors_cache,
        args.authors_dir,
        offline=args.offline,
        sheet_snapshots=cache["sheet_snapshots"],
    )
    print(
        f"Collected {contributors['total_contributors']} unique contributors "
        f"({contributors['contributors_with_orcid']} with valid ORCID iD; "
        f"sources={contributors['source_counts']})"
    )

    updated = 0
    unbacked_failures = 0
    if not args.offline:
        updated, unbacked_failures = refresh_stale_orcids(
            contributors["orcids"], cache, today, cutoff, args.refresh, args.workers
        )
        if updated or snapshots_updated:
            atomic_write_json(args.cache, cache)
            print(f"Saved cache ({len(cache['orcids'])} ORCIDs) to {args.cache}")
    else:
        print("Offline mode: using existing cache only.")

    if unbacked_failures > 0:
        if has_valid_existing_output(args.output) and not args.strict:
            print(
                f"::warning::Transient API failures left {unbacked_failures} uncached ORCID(s) unresolved; "
                f"preserving existing {args.output} to avoid writing reduced coverage.",
                file=sys.stderr,
            )
            return 0
        print(
            f"ERROR: transient API failures left {unbacked_failures} uncached ORCID(s) unresolved "
            f"and no usable prior {args.output} is preserved; aborting.",
            file=sys.stderr,
        )
        return 1

    payload = build_map_payload(contributors, cache, today)
    if not payload["cities"]:
        print(
            f"ERROR: no resolved cities produced; leaving {args.output} unchanged.",
            file=sys.stderr,
        )
        return 1

    atomic_write_json(args.output, payload)
    s = payload["summary"]
    print(
        f"Wrote {args.output}: {s['mapped_contributors']} mapped contributors "
        f"({s['coverage_pct']}% of {s['total_contributors']} total, "
        f"{s['orcid_coverage_pct']}% of {s['contributors_with_orcid']} ORCIDs) "
        f"across {s['cities']} cities and {s['countries']} countries/regions "
        f"(+{s['country_only_contributors']} country-only, {s['unresolved_orcid_contributors']} unresolved)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

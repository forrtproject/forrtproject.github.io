#!/usr/bin/env python3
"""Archive FORRT newsletter issues sent through EmailOctopus on forrt.org.

Source: the EmailOctopus API v2 (https://api.emailoctopus.com), read with the
EMAILOCTOPUS_API_KEY environment variable. EmailOctopus's own web versions are
signed links that the API does not return, so each issue is hosted here.

Outputs:

    data/newsletters.json                 one entry per issue, newest first
    static/newsletters/YYYY-MM/index.html standalone copy of each issue
    static/newsletters/images/*.webp      the issues' images, converted to WebP

An issue is a sent campaign named "<Month> Newsletter" or "<Month> <Year>
Newsletter" (anything may follow, e.g. "June Newsletter Edit"); other sent
campaigns with "newsletter" in their name are reported as warnings. The month
comes from that name, because issues often go out early in the following
month. Without a year in the name, the year is the sending year, moved back or
forward one where the named month and the sending month are far apart (a
December issue sent in January). If several campaigns name the
same month, the one sent last is the issue, so a corrected re-send replaces
the original.

Issues already listed in data/newsletters.json are not fetched again, and
images already downloaded are reused, so earlier copies survive API outages
and images later removed from EmailOctopus. data-processing.yml restores the
previous output from the build-resources branch before running this script.

The script never fails the pipeline: without a key, or when the API cannot be
reached, it warns and leaves the existing output untouched (exit code 0). An
issue that cannot be archived completely (an image fails to download, or the
HTML contains an unknown merge tag) is skipped with a warning and retried on
the next run.

Usage:
    EMAILOCTOPUS_API_KEY=... python3 scripts/sync_newsletters.py
"""

import calendar
from datetime import datetime
import hashlib
import html
import io
import json
import os
from pathlib import Path
import re
import sys
import urllib.error
import urllib.request

API = "https://api.emailoctopus.com"
SITE = "https://forrt.org"
USER_AGENT = "forrt.org newsletter archive"
TIMEOUT = 60
# Emails are at most 700 px wide; twice that keeps images sharp on high-density screens.
MAX_IMAGE_WIDTH = 1400

DATA_FILE = Path("data/newsletters.json")
ARCHIVE_DIR = Path("static/newsletters")
IMAGE_DIR = ARCHIVE_DIR / "images"

MONTHS = {name.lower(): number for number, name in enumerate(calendar.month_name) if name}
ISSUE_NAME = re.compile(r"^\s*(%s)\s+(?:(\d{4})\s+)?newsletter\b" % "|".join(MONTHS), re.IGNORECASE)
IMG_SRC = re.compile(r"""(<img\b[^>]*?\ssrc\s*=\s*)(["'])(.*?)\2""", re.IGNORECASE | re.DOTALL)
# Markup an email never needs; an issue containing any of it is not published.
EXECUTABLE = re.compile(r"<\s*(script|iframe|object|embed|form)\b|\son\w+\s*=|javascript:", re.IGNORECASE)
IMG_TAG = re.compile(r"<img\b[^>]*>", re.IGNORECASE)
# Preview text that only says the email is FORRT's newsletter ("This is FORRT's newsletter informing the
# larger community about our activities") is left out of the meta description.
STOCK_PREVIEW = re.compile(r"newsletter (?:informing|to inform) the larger community about our activities", re.IGNORECASE)
DESCRIPTION = re.compile(r'(<meta name="description" content="The FORRT newsletter for \w+ \d{4}\.) ([^"]*)(">)')


class ArchiveError(Exception):
    """An issue cannot be archived completely on this run."""


def warn(message):
    # GitHub Actions shows ::warning:: lines as annotations on the run.
    print("::warning::%s" % message)


# ---------------------------------------------------------------------------
# Choosing issues

def sent_time(campaign):
    return datetime.fromisoformat(campaign["sent_at"].replace("Z", "+00:00"))


def issue_month(campaign):
    """Return (year, month) for a newsletter campaign, or None for any other campaign."""
    if campaign.get("status") != "sent" or not campaign.get("sent_at"):
        return None
    match = ISSUE_NAME.match(campaign.get("name") or "")
    if not match:
        return None
    month = MONTHS[match.group(1).lower()]
    if match.group(2):
        return int(match.group(2)), month
    sent = sent_time(campaign)
    year = sent.year
    if month - sent.month > 6:      # December issue sent in January
        year -= 1
    elif sent.month - month > 6:    # January issue sent in December
        year += 1
    return year, month


def select_issues(campaigns):
    """Map (year, month) to the campaign sent last for that issue."""
    issues = {}
    for campaign in campaigns:
        key = issue_month(campaign)
        if not key and campaign.get("status") == "sent" \
                and "newsletter" in (campaign.get("name") or "").lower():
            warn("Campaign %r was sent but its name gives no issue month (expected "
                 "'<Month> Newsletter'); it is not archived." % campaign.get("name"))
        if key and (key not in issues or sent_time(campaign) > sent_time(issues[key])):
            issues[key] = campaign
    return issues


# ---------------------------------------------------------------------------
# Network

def request(url, headers=None):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, **(headers or {})})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as response:
        return response.read()


def fetch_campaigns(key):
    """All campaigns, following the API's cursor pagination."""
    campaigns, url = [], API + "/campaigns?limit=100"
    while url:
        page = json.loads(request(url, {"Authorization": "Bearer " + key}))
        campaigns.extend(page.get("data") or [])
        url = ((page.get("paging") or {}).get("next") or {}).get("url")
        if url and url.startswith("/"):
            url = API + url
    return campaigns


# ---------------------------------------------------------------------------
# Building one issue's page

def to_webp(raw):
    from PIL import Image  # Imported here so the selection logic needs no Pillow.

    image = Image.open(io.BytesIO(raw))
    out = io.BytesIO()
    if getattr(image, "is_animated", False):
        image.save(out, "WEBP", save_all=True, quality=90)
    else:
        if image.mode not in ("RGB", "RGBA"):
            image = image.convert("RGBA" if "transparency" in image.info or "A" in image.mode else "RGB")
        image.thumbnail((MAX_IMAGE_WIDTH, MAX_IMAGE_WIDTH * 4))
        image.save(out, "WEBP", quality=90, method=6)
    return out.getvalue()


def local_image(url, root):
    """Download an image once and return its site path."""
    name = hashlib.sha256(url.encode()).hexdigest()[:20] + ".webp"
    path = root / IMAGE_DIR / name
    if not path.exists():
        try:
            data = to_webp(request(html.unescape(url)))
        except Exception as error:  # Network, HTTP and decoding errors alike.
            raise ArchiveError("image %s: %s" % (url, error)) from error
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    return "/" + (IMAGE_DIR / name).as_posix().removeprefix("static/")


def page_html(campaign, year, month, root):
    """The campaign's HTML, made safe and self-contained for forrt.org."""
    source = (campaign.get("content") or {}).get("html") or ""
    if not source.strip():
        raise ArchiveError("no HTML content")
    label = "%s %d" % (calendar.month_name[month], year)
    preview = (campaign.get("preview_text") or "").strip()
    page = source.replace("\r\n", "\n")

    # Merge tags EmailOctopus fills in per recipient.
    page = re.sub(r"\{%\s*if\s+PreviewText\s*%\}(.*?)\{%\s*endif\s*%\}",
                  lambda m: m.group(1) if preview else "", page, flags=re.DOTALL)
    page = page.replace("{{PreviewText}}", html.escape(preview))
    page = page.replace("{{SenderInfo}}", "FORRT")
    page = re.sub(r'<a\b[^>]*href="\{\{UnsubscribeURL\}\}"[^>]*>(.*?)</a>', r"\1", page,
                  flags=re.DOTALL | re.IGNORECASE)
    page = page.replace("{{RewardsURL}}", "https://emailoctopus.com/")
    leftover = sorted(set(re.findall(r"\{\{.*?\}\}|\{%.*?%\}", page)))
    if leftover:
        raise ArchiveError("unknown merge tags %s" % ", ".join(leftover))
    return finish_page(page, year, month, preview, root)


def finish_page(page, year, month, preview, root):
    """Make an email's HTML a self-contained forrt.org page."""
    label = "%s %d" % (calendar.month_name[month], year)

    # Local copies of every image, each with an alt attribute.
    if EXECUTABLE.search(page):
        raise ArchiveError("HTML contains scripts, frames, forms or event handlers")
    page = IMG_SRC.sub(lambda m: '%s"%s"' % (m.group(1), local_image(m.group(3), root)), page)
    remote = [tag for tag in IMG_TAG.findall(page) if re.search(r"srcset|https?:", tag, re.I)]
    if remote:
        raise ArchiveError("images that could not be copied: %s" % remote[0][:120])
    page = IMG_TAG.sub(lambda m: m.group(0) if re.search(r"\salt=", m.group(0), re.I)
                       else m.group(0)[:4] + ' alt=""' + m.group(0)[4:], page)

    # The archive bar holds the page's only <h1>; the email's headings keep h1 sizing.
    page = re.sub(r"<h1\b", "<h2 data-email-h1", page, flags=re.IGNORECASE)
    page = re.sub(r"</h1\s*>", "</h2>", page, flags=re.IGNORECASE)
    page = tidy_page(page)

    title = "FORRT Newsletter, %s" % label
    description = "The FORRT newsletter for %s." % label
    if preview and not STOCK_PREVIEW.search(preview):
        description += " " + preview
    url = "%s/newsletters/%04d-%02d/" % (SITE, year, month)
    head = (
        '<meta name="description" content="%s">\n'
        '<link rel="canonical" href="%s">\n'
        "<style>h2[data-email-h1]{font-size:2em}"
        ".forrt-archive-bar{font-family:Arial,Helvetica,sans-serif;font-size:14px;"
        "text-align:center;padding:10px 16px;background:#fefdf6}"
        ".forrt-archive-bar a{color:#980000}"
        ".forrt-archive-bar h1{display:inline;font-size:inherit;font-weight:normal;margin:0}</style>\n"
    ) % (html.escape(description), url)
    page, titled = re.subn(r"<title\b[^>]*>.*?</title\s*>", lambda m: "<title>%s</title>" % html.escape(title),
                           page, count=1, flags=re.IGNORECASE | re.DOTALL)
    if not titled:
        head = "<title>%s</title>\n" % html.escape(title) + head
    page, headed = re.subn(r"</head>", head + "</head>", page, count=1, flags=re.IGNORECASE)
    bar = ('<div class="forrt-archive-bar"><a href="/newsletters/">&larr; FORRT newsletter archive</a>'
           " &middot; <h1>%s</h1></div>" % html.escape(title))
    page, bodied = re.subn(r"(<body\b[^>]*>)", r"\1" + bar.replace("\\", "\\\\"), page, count=1,
                           flags=re.IGNORECASE)
    if not (headed and bodied):
        raise ArchiveError("HTML has no <head> or <body>")
    return archive_page(page)


# Accessible names for links whose only content is an image with alt="".
LINK_NAMES = [
    (re.compile(r"^https://forrt\.org/?$"), "FORRT homepage"),
    (re.compile(r"^https://forrt\.org/about/get-involved/#calendar$"), "FORRT community calendar"),
    (re.compile(r"^https://forrt\.org/about/get-involved/?$"), "Get involved with FORRT"),
    (re.compile(r"^https://join\.slack\.com/t/forrt/"), "Join FORRT on Slack"),
]


def name_image_link(match):
    """Give an image-only link with empty alt text a name from its destination."""
    tag, inner = match.group(1), match.group(2)
    if re.sub(r"<[^>]+>|&nbsp;|\s", "", inner) or re.search(r'\salt="[^"]*[^"\s]', inner):
        return match.group(0)
    href = re.search(r'\shref="([^"]*)"', tag)
    for pattern, name in LINK_NAMES:
        if href and pattern.search(href.group(1)):
            return tag + re.sub(r'\salt=""', ' alt="%s"' % name, inner, count=1) + "</a>"
    return match.group(0)


def tidy_page(page):
    """Document-level fixes for an archived email. Safe to apply more than once."""
    # One HTML5 doctype, an English page language and a zoomable viewport.
    page = re.sub(r"\A\s*(<!doctype[^>]*>\s*)*", "<!doctype html>\n", page, count=1, flags=re.IGNORECASE)
    page = re.sub(r"<html\b(?![^>]*\slang=)", '<html lang="en"', page, count=1, flags=re.IGNORECASE)
    page = re.sub(r'<meta\s+name="viewport"[^>]*>', "", page, flags=re.IGNORECASE)
    page = re.sub(r"(<head\b[^>]*>)", r'\1<meta name="viewport" content="width=device-width, initial-scale=1">',
                  page, count=1, flags=re.IGNORECASE)
    # Only the last </body> closes the document.
    closes = len(re.findall(r"</body\s*>", page, flags=re.IGNORECASE))
    if closes > 1:
        page = re.sub(r"</body\s*>", "", page, count=closes - 1, flags=re.IGNORECASE)
    # Links: no surrounding whitespace in href (a trailing &nbsp; breaks DOIs), HTTPS for forrt.org.
    page = re.sub(r'(\shref=")(?:\s|\xa0|&nbsp;)*(.*?)(?:\s|\xa0|&nbsp;)*"', r'\1\2"', page)
    page = re.sub(r'(\shref=")http://(?:www\.)?forrt\.org', r"\1https://forrt.org", page)
    page = re.sub(r"(<a\b[^>]*>)(.*?)</a>", name_image_link, page, flags=re.IGNORECASE | re.DOTALL)
    return page


# ---------------------------------------------------------------------------

# The archive page's own parts, in the site's look: a skip link, a breadcrumb, the title and a
# main landmark around the email, set in the site's fonts (DESIGN.md §7, §12).
ARCHIVE_STYLE = (
    '<style id="forrt-archive">'
    '@font-face{font-family:"Source Sans 3";src:url(/fonts/source-sans-3-var.woff2) format("woff2");'
    "font-weight:200 900;font-display:swap}"
    '@font-face{font-family:Newsreader;src:url(/fonts/newsreader-var.woff2) format("woff2");'
    "font-weight:200 800;font-display:swap}"
    'body :is(p,li,td,div,span,a,strong,em,b,i):not(:is(h1,h2,h3,h4) *){font-family:"Source Sans 3","Segoe UI",system-ui,sans-serif,'
    '"Apple Color Emoji","Segoe UI Emoji","Noto Color Emoji"!important}'
    "body :is(h1,h2,h3,h4),body :is(h1,h2,h3,h4) *{font-family:Newsreader,Georgia,serif!important}"
    "h2[data-email-h1]{font-size:2em}"
    "#templatePreheader[data-forrt-empty]{display:none!important}"
    # Images and tables wider than a phone (a 600 px banner) shrink to the screen instead of pushing it sideways.
    "#main img{max-width:100%!important;height:auto!important}#main table{max-width:100%!important}"
    # Readable prose and footer (DESIGN.md §6, §7, §12): normal line spacing, the Mailchimp footer's
    # light grey on mid grey (1.8:1) becomes ink on the page, and its copyright line is not italic.
    "#main :is(p,li,.mcnTextContent,.text-block){line-height:1.5!important}"
    "#templateFooter{background:transparent!important}"
    "#templateFooter,#templateFooter *{color:#1f2a37!important;font-style:normal!important}"
    "#templateFooter a{color:#0b5a87!important}"
    # The social icons are 24 px pictures; padding makes each a 44 px target (DESIGN.md §9).
    '#main [class*="mcnFollow"] a{display:inline-block;padding:10px}'
    '#main td.mcnFollowIconContent{width:auto!important}#main [class*="mcnFollow"] img{max-width:none!important}'
    ".forrt-pager{max-width:640px;margin:32px auto 0;padding:16px;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);align-items:center;gap:4px 24px;"
    'font:17px/1.4 "Source Sans 3",system-ui,sans-serif}'
    ".forrt-pager a{display:inline-flex;align-items:center;min-height:44px;color:#0b5a87;text-decoration:underline;text-underline-offset:3px}"
    # One layout at every width and text size, in reading order: previous on the left and next on the right
    # (DESIGN.md §8), the archive centred below them. Empty placeholders keep their cells; long labels wrap.
    ".forrt-pager>:nth-child(2){justify-self:end;text-align:right}"
    ".forrt-pager>:nth-child(3){grid-column:1/-1;justify-self:center}"
    ".forrt-pager a{overflow-wrap:anywhere}"
    ".forrt-skip{position:absolute;left:-9999px}"
    ".forrt-skip:focus{left:16px;top:8px;z-index:9;padding:8px 14px;background:#fff;color:#1f2a37}"
    '.forrt-archive-bar{max-width:640px;margin:0 auto;padding:20px 16px 16px;font:17px/1.4 "Source Sans 3",system-ui,sans-serif;color:#1f2a37}'
    ".forrt-archive-bar nav{margin-bottom:6px}"
    ".forrt-archive-bar a{color:#0b5a87;text-decoration:underline;text-underline-offset:3px}"
    ".forrt-archive-bar h1{margin:0;font:500 32px/1.15 Newsreader,Georgia,serif}"
    "</style>"
)
OLD_STYLE = re.compile(r'<style>h2\[data-email-h1\].*?</style>|<style id="forrt-archive">.*?</style>', re.DOTALL)
ARCHIVE_BAR = re.compile(r'(?:<a class="forrt-skip"[^>]*>[^<]*</a>)?<(div|header) class="forrt-archive-bar">'
                         r".*?<h1>(.*?)</h1>.*?</\1>(?:<main id=\"main\"[^>]*>)?", re.DOTALL)
HIDDEN = re.compile(r"<(\w+)\b[^>]*display:\s*none[^>]*>.*?</\1\s*>", re.DOTALL | re.IGNORECASE)


def mark_empty_preheader(page):
    """Mark a Mailchimp preheader that shows nothing, so the archive hides its empty band. A preheader
    with an image or visible text (several 2024-25 issues put their banner there) stays."""
    start = page.find('id="templatePreheader"')
    if start < 0 or "data-forrt-empty" in page[start:start + 200]:
        return page
    end = page.find('id="templateHeader"', start)
    part = page[page.find(">", start) + 1:end if end > 0 else start + 20000]
    # The slice ends inside the next section's opening tag; drop that, and Outlook's conditional comments.
    part = re.sub(r"<!--.*?-->", "", part[:part.rfind("<")], flags=re.DOTALL)
    if re.search(r"<img\b", part, re.IGNORECASE):
        return page
    text = re.sub(r"<[^>]*>|&nbsp;|\s", "", HIDDEN.sub("", part))
    if text:
        return page
    return page[:start] + 'id="templatePreheader" data-forrt-empty' + page[start + len('id="templatePreheader"'):]
# Lines that only make sense in an inbox.
EMAIL_ONLY = [
    re.compile(r'<a\b[^>]*>\s*Add us to your address book\s*</a>(?:<br>\s*)*', re.IGNORECASE),
    re.compile(r"<strong>\s*Add us to your address book\s*</strong>", re.IGNORECASE),
    re.compile(r"Want to change how you receive these emails\?<br>\s*You can update your preferences or "
               r"unsubscribe from this list\.(?:<br>)?", re.IGNORECASE),
    re.compile(r"<span\b[^>]*>(?:<br>)?\s*You can\s*</span>\s*unsubscribe\s*<span\b[^>]*>\s*at any time from "
               r"these newsletters\.(?:&nbsp;)?\s*</span>(?:<br>)?", re.IGNORECASE),
]


def larger_type(match):
    """Email text under 15 px set at the site's sizes: small print 15 px, text 17 px (DESIGN.md §7)."""
    size = float(match.group(2))
    if 9 <= size < 12:
        return match.group(1) + "15px"
    if 12 <= size < 15:
        return match.group(1) + "17px"
    return match.group(0)


def archive_page(page):
    """Give an archived email the site's page parts. Safe to apply more than once."""
    page = OLD_STYLE.sub("", page)
    page = DESCRIPTION.sub(lambda m: m.group(1) + m.group(3) if STOCK_PREVIEW.search(m.group(2)) else m.group(0),
                           page, count=1)
    page = re.sub(r"</head>", ARCHIVE_STYLE + "</head>", page, count=1, flags=re.IGNORECASE)
    bar = (
        '<a class="forrt-skip" href="#main">Skip to the newsletter</a>'
        '<header class="forrt-archive-bar"><nav aria-label="Breadcrumb"><a href="/">Home</a> / About FORRT / '
        '<a href="/newsletters/">Newsletters</a></nav><h1>%s</h1></header><main id="main" tabindex="-1">'
    )
    page = ARCHIVE_BAR.sub(lambda m: bar % m.group(2), page, count=1)
    page = mark_empty_preheader(page)
    # An email heading with no name (a spacer, or a picture with empty alt text) is a block, not an empty stop for
    # screen readers. Words, or a picture with alt text, give a heading its name, so those stay headings.
    page = re.sub(r"<h2 data-email-h1([^>]*)>(.*?)</h2>",
                  lambda m: m.group(0) if re.sub(r"<[^>]*>|&nbsp;|\s", "", m.group(2))
                  or re.search(r'<img\b[^>]*\salt="[^"]*[^"\s][^"]*"', m.group(2))
                  else "<div data-email-h1%s>%s</div>" % (m.group(1), m.group(2)), page, flags=re.DOTALL)
    # Restore headings an earlier run turned into blocks although a picture's alt text names them.
    page = re.sub(r"<div data-email-h1([^>]*)>(.*?)</div>",
                  lambda m: "<h2 data-email-h1%s>%s</h2>" % (m.group(1), m.group(2))
                  if re.search(r'<img\b[^>]*\salt="[^"]*[^"\s][^"]*"', m.group(2)) and "<div" not in m.group(2)
                  else m.group(0), page, flags=re.DOTALL)
    if "</main>" not in page:
        closes = [m.start() for m in re.finditer(r"</body\s*>", page, flags=re.IGNORECASE)]
        if closes:
            page = page[:closes[-1]] + "</main>" + page[closes[-1]:]
    for pattern in EMAIL_ONLY:
        page = pattern.sub("", page)
    page = re.sub(r"(font-size:\s*)(\d+(?:\.\d+)?)px", larger_type, page, flags=re.IGNORECASE)
    return page


PAGER = re.compile(r'<nav class="forrt-pager".*?</nav>', re.DOTALL)


def issue_label(folder):
    year, month = folder.split("-")
    return "%s %s" % (calendar.month_name[int(month)], year)


def with_pager(page, previous, following):
    """Previous and next issue links at the end of the newsletter, then the archive."""
    parts = []
    parts.append('<a href="/newsletters/%s/" rel="prev">&larr; %s</a>' % (previous, issue_label(previous)) if previous else "<span></span>")
    parts.append('<a href="/newsletters/%s/" rel="next">%s &rarr;</a>' % (following, issue_label(following)) if following else "<span></span>")
    parts.append('<a href="/newsletters/">Newsletter archive</a>')
    nav = '<nav class="forrt-pager" aria-label="Other issues">%s</nav>' % "".join(parts)
    page = PAGER.sub("", page)
    return page.replace("</main>", nav + "</main>", 1)


def restyle_archive(root):
    """Apply archive_page to every archived issue, including ones restored from earlier runs, and link
    each issue to the ones before and after it."""
    changed = 0
    paths = sorted(p for p in (root / ARCHIVE_DIR).glob("*/index.html") if re.match(r"\d{4}-\d{2}$", p.parent.name))
    folders = [p.parent.name for p in paths]
    for i, path in enumerate(paths):
        before = path.read_text(encoding="utf-8")
        after = with_pager(archive_page(before), folders[i - 1] if i else None,
                           folders[i + 1] if i + 1 < len(folders) else None)
        if after != before:
            path.write_text(after, encoding="utf-8")
            changed += 1
    return changed


def entry_for(campaign, year, month):
    return {
        "id": campaign["id"],
        "year": year,
        "month": calendar.month_name[month],
        "month_number": month,
        "sent_at": campaign["sent_at"],
        "url": "/newsletters/%04d-%02d/" % (year, month),
    }


def sync(campaigns, root, existing):
    """Archive new issues; return the updated list of entries."""
    entries = {(e["year"], e["month_number"]): e for e in existing}
    for (year, month), campaign in sorted(select_issues(campaigns).items()):
        current = entries.get((year, month))
        if current and current["id"] == campaign["id"] \
                and (root / ARCHIVE_DIR / ("%04d-%02d" % (year, month)) / "index.html").exists():
            continue
        try:
            page = page_html(campaign, year, month, root)
        except ArchiveError as error:
            warn("Newsletter %s %d not archived: %s" % (calendar.month_name[month], year, error))
            continue
        out = root / ARCHIVE_DIR / ("%04d-%02d" % (year, month)) / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page, encoding="utf-8")
        entries[(year, month)] = entry_for(campaign, year, month)
        print("Archived %s %d (%s)" % (calendar.month_name[month], year, campaign["id"]))
    return sorted(entries.values(), key=lambda e: (e["year"], e["month_number"]), reverse=True)


def load_existing(path):
    try:
        return json.loads(path.read_text(encoding="utf-8")).get("issues", [])
    except FileNotFoundError:
        return []


def main():
    root = Path(__file__).resolve().parents[1]
    data_path = root / DATA_FILE
    existing = load_existing(data_path)
    print("Existing archive: %d issues" % len(existing))

    restyled = restyle_archive(root)
    if restyled:
        print("Restyled %d archived issues" % restyled)

    key = os.environ.get("EMAILOCTOPUS_API_KEY", "").strip()
    if not key:
        warn("EMAILOCTOPUS_API_KEY is not set; newsletter archive left unchanged.")
        return 0
    try:
        campaigns = fetch_campaigns(key)
    except (urllib.error.URLError, TimeoutError, ValueError, OSError) as error:
        warn("EmailOctopus API unavailable (%s); newsletter archive left unchanged." % error)
        return 0

    issues = sync(campaigns, root, existing)
    restyle_archive(root)  # new issues join the previous/next links
    data = json.dumps({"issues": issues}, indent=2, ensure_ascii=False) + "\n"
    if not data_path.exists() or data_path.read_text(encoding="utf-8") != data:
        data_path.parent.mkdir(parents=True, exist_ok=True)
        data_path.write_text(data, encoding="utf-8")
    print("Newsletter archive: %d issues" % len(issues))
    return 0


if __name__ == "__main__":
    sys.exit(main())

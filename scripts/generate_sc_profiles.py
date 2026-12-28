#!/usr/bin/env python3
"""
Generate steering committee member profiles from Google Sheets CSVs.

This script:
1. Downloads steering committee member list and personal details from Google Sheets
2. Merges data by matching member names
3. Groups members into Strategic, Operations, Steering, and Guidance categories based on 'Section'
4. Sub-groups members into Teams based on 'Team' column
5. Generates a single Hugo content file with static HTML and Vanilla JS
6. Downloads profile pictures from Google Drive

!! content/about/steering-committee/index.md IS GENERATED — DO NOT EDIT IT DIRECTLY !!
    Each run rewrites the whole file. Pictures are downloaded to
    content/authors/<name>/avatar.webp only when that file is missing. Fix a member's details in the steering committee or personal-details sheet
    (SC_CSV_URL, PERSONAL_CSV_URL, or PERSONAL_FALLBACK_CSV_URL below), then re-run and commit the output. No
    workflow runs this script.
"""

import os
import shutil
import re
import unicodedata
import json
import html
from pathlib import Path
from difflib import SequenceMatcher
from urllib.parse import parse_qs, urlparse

# Heavy, network/data-only dependencies. Kept optional so the page templates and render
# helpers in this module can be imported (e.g. by tooling that re-renders the page from
# existing data) without installing pandas/requests/Pillow. main() requires them.
try:
    import pandas as pd
    import requests
    from PIL import Image
    from io import BytesIO
except ImportError:  # pragma: no cover - exercised only when deps are absent
    pd = requests = Image = BytesIO = None

# Configuration
SC_CSV_URL = "https://docs.google.com/spreadsheets/d/e/2PACX-1vRCHSY7WBvzDSSWyUyOVPRbsf5QxO7Mc40hGB7yanfT-rjbcNthMbHvUxT0NJ3AAfLKfx4YiOghByZT/pub?output=csv"
PERSONAL_CSV_URL = "https://docs.google.com/spreadsheets/d/e/2PACX-1vTbY9_zqSqjCEnGlWMgRYkgd0_tJzXVY2efoqQ3TcPC0eIqIOxVnVHVM7lYpgpZRalacEznJpWDalHi/pub?output=csv"
PERSONAL_FALLBACK_CSV_URL = "https://docs.google.com/spreadsheets/d/e/2PACX-1vQxGxmTAbmmUyCITmcj9fI5nHGDp3U7QwtSvNW4LG0NWWr2k2RkU5cGxlVYsHNdQ5xzv55SpmvPk5Ud/pub?output=csv"

# Get the script directory to determine where to save files
SCRIPT_DIR = Path(__file__).parent
REPO_ROOT = SCRIPT_DIR.parent
AUTHORS_DIR = REPO_ROOT / "content" / "authors"
SC_PAGE_DIR = REPO_ROOT / "content" / "about" / "steering-committee"
STATIC_IMG_DIR = REPO_ROOT / "static" / "img" / "steering-committee"

# Category Definitions
CATEGORY_MAPPING = {
    "Focus Areas": "strategic",
    "Strategic Focus Areas": "strategic",
    "Operations": "operations",
    "FORRT Stewards": "operations",
    "Steering Committee": "steering",
    "Governance": "steering",
    "Guidance": "guidance",
    "Guidance & Oversight": "guidance"
}

CATEGORY_DETAILS = {
    "strategic": {
        "title": "Strategic Focus Areas",
        "description": "Core mission-driven teams advancing open scholarship, social justice, and community sustainability.",
        "icon": '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/></svg>'
    },
    "operations": {
        "title": "Operations & Stewardship",
        "description": "Infrastructure, community management, ethical oversight, and support systems powering FORRT.",
        "icon": '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12.22 2h-.44a2 2 0 0 0-2 2v.18a2 2 0 0 1-1 1.73l-.43.25a2 2 0 0 1-2 0l-.15-.08a2 2 0 0 0-2.73.73l-.22.38a2 2 0 0 0 .73 2.73l.15.1a2 2 0 0 1 1 1.72v.51a2 2 0 0 1-1 1.74l-.15.09a2 2 0 0 0-.73 2.73l.22.38a2 2 0 0 0 2.73.73l.15-.08a2 2 0 0 1 2 0l.43.25a2 2 0 0 1 1 1.73V20a2 2 0 0 0 2 2h.44a2 2 0 0 0 2-2v-.18a2 2 0 0 1 1-1.73l.43-.25a2 2 0 0 1 2 0l.15.08a2 2 0 0 0 2.73-.73l.22-.39a2 2 0 0 0-.73-2.73l-.15-.1a2 2 0 0 1-1-1.74v-.47a2 2 0 0 1 1-1.74l.15-.09a2 2 0 0 0 .73-2.73l-.22-.38a2 2 0 0 0-2.73-.73l-.15.08a2 2 0 0 1-2 0l-.43-.25a2 2 0 0 1-1-1.73V4a2 2 0 0 0-2-2z"/><circle cx="12" cy="12" r="3"/></svg>'
    },
    "steering": {
        "title": "Strategic Facilitation & Integration",
        "description": "Synthesising community efforts to maintain alignment with FORRT’s mission and vision.",
        "icon": '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="5" r="3"/><line x1="12" x2="12" y1="22" y2="8"/><path d="M5 12H2a10 10 0 0 0 20 0h-3"/></svg>'
    },
    "guidance": {
        "title": "Guidance & Oversight",
        "description": 'Independent ethical guidance and long-term stewardship. To raise a concern or talk something through in confidence, see our <a href="/about/confidential-advisor-ombuds/">Confidential Advisor & Ombuds</a> page.',
        "icon": '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s-7-3.5-7-9.5V6l7-3 7 3v6.5C19 18.5 12 22 12 22z"/><path d="m9 12 2 2 4-4"/></svg>'
    }
}

# HTML Templates - Custom CSS (External)
PAGE_TEMPLATE = r"""
<!-- External CSS -->
<link rel="stylesheet" href="/css/steering-committee.css">

<div id="sc-container" class="col-lg-12">
    <nav class="sc-nav">
        <a href="#strategic">Strategic Focus Areas</a>
        <a href="#operations">Operations & Stewardship</a>
        <a href="#steering">Strategic Facilitation & Integration</a>
        <a href="#guidance">Guidance & Oversight</a>
    </nav>
    <div>
        __CONTENT__
    </div>
    <div id="modals-container">
        __MODALS__
    </div>
</div>

<script>
document.addEventListener('DOMContentLoaded', () => {
    let lastTrigger = null;

    const closeActiveModal = (modal) => {
        if (!modal) return;
        modal.classList.remove('active');
        document.body.style.overflow = '';
        if (!window.__scManaged && lastTrigger && typeof lastTrigger.focus === 'function') {
            lastTrigger.focus();
            lastTrigger = null;
        }
    };

    window.openModal = (id) => {
        const modal = document.getElementById(`modal-${id}`);
        if (modal) {
            if (!window.__scManaged && document.activeElement && document.activeElement !== document.body) {
                lastTrigger = document.activeElement;
            }
            modal.classList.add('active');
            document.body.style.overflow = 'hidden';
            if (!window.__scManaged) {
                const closeBtn = modal.querySelector('.sc-close-btn');
                if (closeBtn) closeBtn.focus();
            }
        }
    };

    window.closeModal = (id) => {
        closeActiveModal(document.getElementById(`modal-${id}`));
    };

    document.querySelectorAll('.sc-modal-backdrop').forEach(backdrop => {
        backdrop.addEventListener('click', (e) => {
            if (e.target === backdrop) {
                closeActiveModal(backdrop);
            }
        });
    });

    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape' && !window.__scManaged) {
            closeActiveModal(document.querySelector('.sc-modal-backdrop.active'));
        }
    });
});
</script>
"""

SECTION_TEMPLATE = r"""
<section class="sc-section" id="{type}">
    <div class="sc-section-header">
        <div class="sc-section-title">
            {icon}
            <span>{title}</span>
        </div>
        <p class="sc-section-desc">{description}</p>
    </div>
    <div class="sc-grid">
        {cards}
    </div>
</section>
"""

# Distinct, white-text-legible colour per team within a section. Operations has the most
# teams (10), so the palette has 10 entries; sections restart the index, so no repeats
# occur within a single section.
TEAM_COLORS = [
    "#0f766e", "#2563eb", "#7c3aed", "#be123c", "#b45309",
    "#0891b2", "#4d7c0f", "#db2777", "#475569", "#a16207",
]

# How far a tile's connecting bar reaches past its right edge to bridge the flex gap to
# the next tile in the same team (the grid gap is 1rem). Last tile in a team gets 0px, so
# the bar stops cleanly; tiles mid-team extend, and at a row break the bar is clipped at
# the row edge and resumes on the next row — a visible "this team continues" cue.
BAR_EXTEND = "calc(1rem + 1px)"

TEAM_TITLE_CARD_TEMPLATE = r"""
<div class="sc-title-card" style="--team-color:{color};--bar-extend:{extend}">
    <span class="sc-title-label">Team</span>
    <h3 class="sc-title-text">{name}</h3>
    <span class="sc-cbar"></span>
</div>
"""

# Connected member card (teams with a title card): coloured connecting bar links it to its team.
# Uses only phrasing content inside <button> so the generated HTML is valid HTML5.
MEMBER_CARD_TEMPLATE = r"""
<button type="button" class="sc-card" onclick="openModal('{id}')" aria-haspopup="dialog" aria-controls="modal-{id}" style="--team-color:{color};--bar-extend:{extend}">
    <span class="sc-card-photo">
        {img_content}
        <span class="sc-card-overlay" aria-hidden="true"></span>
    </span>
    <span class="sc-card-content">
        <span class="sc-card-name">{name}</span>
        <span class="sc-card-role">{role}</span>
    </span>
    <span class="sc-cbar" aria-hidden="true"></span>
</button>
"""

# Plain member card (sections without team titles, e.g. Steering & Guidance): no team bar.
MEMBER_CARD_PLAIN_TEMPLATE = r"""
<button type="button" class="sc-card" onclick="openModal('{id}')" aria-haspopup="dialog" aria-controls="modal-{id}">
    <span class="sc-card-photo">
        {img_content}
        <span class="sc-card-overlay" aria-hidden="true"></span>
    </span>
    <span class="sc-card-content">
        <span class="sc-card-name">{name}</span>
        <span class="sc-card-role">{role}</span>
    </span>
</button>
"""

MODAL_TEMPLATE = r"""
<div id="modal-{id}" class="sc-modal-backdrop" role="dialog" aria-modal="true" aria-labelledby="modal-{id}-name">
    <div class="sc-modal-content">
        <div class="sc-modal-header">
            <button type="button" onclick="closeModal('{id}')" class="sc-close-btn" aria-label="Close profile">
                <svg aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 6 6 18"/><path d="m6 6 18 12"/></svg>
            </button>
        </div>
        <div class="sc-modal-body">
            <div class="sc-modal-layout">
                <div class="sc-modal-sidebar">
                    <div class="sc-modal-img">
                        {img_content_large}
                    </div>
                    <div class="sc-social-links">
                        {social_links}
                    </div>
                </div>
                <div class="sc-modal-main">
                    <h3 id="modal-{id}-name" class="sc-modal-name">{name}</h3>
                    <p class="sc-modal-role">{role}</p>{bio_block}
                </div>
            </div>
        </div>
    </div>
</div>
"""

ICONS = {
    "twitter": '<svg aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 4s-.7 2.1-2 3.4c1.6 10-9.4 17.3-12.7 12.5S1.2 13 5.3 11c-4.5-1.4-5-7.3-1.9-8.8C7 5 9 9 10 9s-1-1.5-1-4c0-2 .5-4 2.5-4 1.3 0 2.5 1 2.5 1 1.5 0 2.5-1 2.5-1 .5 1.5 1 2.5 1 2.5z"/></svg>',
    "linkedin": '<svg aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"/><rect width="4" height="12" x="2" y="9"/><circle cx="4" cy="4" r="2"/></svg>',
    "globe": '<svg aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><line x1="2" x2="22" y1="12" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/></svg>',
    "mail": '<svg aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/></svg>'
}

def normalize_name(name):
    if pd.isna(name): return ""
    name = str(name).strip()
    name = re.sub(r'\b(Dr|Dr\.|Mr|Mr\.|Ms|Ms\.|Mrs|Prof|Prof\.)\s+', '', name, flags=re.IGNORECASE)
    name = re.sub(r'\*', '', name)
    # Parenthesised notes such as "(gmail)" or "(Assist. Prof)" are not part of the name.
    name = re.sub(r'\([^)]*\)', '', name)
    name = unicodedata.normalize('NFKD', name)
    name = name.encode('ascii', 'ignore').decode('ascii')
    name = re.sub(r'\s+', ' ', name).strip()
    return name.lower()

def display_name(name):
    """Name as supplied on the personal-details form, in one house style: 'Dr' without a
    full stop (also for 'dr.'), and a trailing ', PhD' shown as a leading 'Dr'. Other
    titles ('Prof', ', M.Sc.', ', PhD Student') stay as supplied."""
    name = re.sub(r'\s+', ' ', str(name)).strip()
    name = re.sub(r'^dr\.?\s+', 'Dr ', name, flags=re.IGNORECASE)
    phd = re.match(r'^(.*?),\s*PhD$', name)
    if phd:
        name = phd.group(1).strip()
        if not re.match(r'^(Dr|Prof)\b', name):
            name = f"Dr {name}"
    return name

def strip_title(name):
    """Drop a leading 'Dr'/'Prof', post-nominals and parenthesised titles such as
    '(Assist. Prof)', so initials and folder names come from the names alone."""
    name = re.sub(r'\([^)]*\)', ' ', name).split(',')[0]
    name = re.sub(r'^(Dr|Prof)\.?\s+', '', name.strip(), flags=re.IGNORECASE)
    return re.sub(r'\s+', ' ', name).strip()

def render_bio(bio):
    """Bio line for MODAL_TEMPLATE's {bio_block}, indented to sit under the role; an empty
    string when no bio was supplied, so the modal has no bio line at all."""
    if not bio:
        return ""
    return f'\n                    <div class="sc-modal-bio">{html.escape(bio)}</div>'

def match_key(name):
    """Key that identifies one person across the roster, the personal-details form and the
    fallback sheet: normalize_name() of the name without post-nominals (', PhD') or
    parenthesised notes ('(gmail)'). Notes go first, so a comma inside one cannot cut the
    name short."""
    if pd.isna(name): return ""
    name = re.sub(r'\([^)]*\)', ' ', str(name)).split(',')[0]
    return normalize_name(name)

def similarity(a, b):
    return SequenceMatcher(None, a, b).ratio()

def find_match(name, candidates, threshold=0.6):
    normalized = match_key(name)
    best_match = None
    best_score = threshold
    for candidate in candidates:
        normalized_candidate = match_key(candidate)
        score = similarity(normalized, normalized_candidate)
        if score > best_score:
            best_score = score
            best_match = candidate
    return best_match

def find_existing_author_dir(personal_name, authors_dir):
    """Reuse an existing content/authors/<slug> folder for this person instead of minting
    a new one. The same person's name can be spelled slightly differently across the SC
    roster sheet, the personal-details form, and a pre-existing blog-post author folder
    (extra/missing hyphen, "Dr" prefix, middle initial) — matching a fresh slug from
    sanitize_filename() alone would create a duplicate directory every time one of those
    sources disagrees with what's already on disk.

    Returns None when no folder matches or the name fits more than one folder: a wrong
    folder shows another person's photo, while a new folder at worst duplicates one.
    """
    dirs = sorted(d.name for d in authors_dir.iterdir() if d.is_dir())
    exact = sanitize_filename(personal_name)
    if exact in dirs:
        return exact
    normalized_target = normalize_name(personal_name)
    # Folders slugged without separators (e.g. "ruthvanderhallenphd") only match once
    # spaces and punctuation are ignored on both sides.
    compact_target = re.sub(r'[^a-z0-9]', '', normalized_target)
    compact_matches = [d for d in dirs if re.sub(r'[^a-z0-9]', '', d.lower()) == compact_target]
    if compact_matches:
        return compact_matches[0] if len(compact_matches) == 1 else None
    # 0.9 is deliberately strict. A typo or a missing middle initial in a longer name
    # still clears it ('giorgia a andreolli' scores 0.94; 'jane a doe' only 0.89), while
    # the two closest existing folders of different people score 0.75 (Nov 2026). A
    # looser threshold risks giving one person another's folder and photo.
    close = [d for d in dirs
             if similarity(normalized_target, normalize_name(d.replace('-', ' '))) > 0.9]
    return close[0] if len(close) == 1 else None

def sanitize_filename(name):
    name = normalize_name(name)
    # Keep hyphens (e.g. "Matvienko-Sikar"): existing author folders are slugged with
    # Hugo's urlize, which preserves hyphens already in the name. Stripping them produced
    # a different slug than the real author folder for any hyphenated surname.
    name = re.sub(r'[^a-z0-9\s-]', '', name)
    name = re.sub(r'\s+', '-', name)
    name = re.sub(r'-+', '-', name).strip('-')
    return name

def get_initials(name):
    parts = name.split()
    if len(parts) >= 2:
        return f"{parts[0][0]}{parts[-1][0]}".upper()
    elif parts:
        return parts[0][0].upper()
    return "??"

def get_google_drive_download_url(share_url):
    try:
        if 'open?id=' in share_url:
            file_id = share_url.split('open?id=')[1]
        elif '/d/' in share_url:
            file_id = share_url.split('/d/')[1].split('/')[0]
        else:
            return None
        return f"https://drive.google.com/uc?export=download&id={file_id}"
    except Exception as e:
        print(f"Error parsing Google Drive URL: {e}")
        return None

def download_image(url, filepath):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        img = Image.open(BytesIO(response.content))
        if img.mode in ('RGBA', 'LA', 'P'):
            rgb_img = Image.new('RGB', img.size, (255, 255, 255))
            rgb_img.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
            img = rgb_img
        img.save(filepath, 'WEBP', quality=85)
        print(f"✓ Downloaded and saved image: {filepath}")
        return True
    except Exception as e:
        print(f"✗ Failed to download image from {url}: {e}")
        return False

def generate_social_links(member):
    links = []
    if member.get('twitter'):
        href = html.escape(str(member["twitter"]), quote=True)
        links.append(f'<a href="{href}" target="_blank" rel="noopener noreferrer" aria-label="Twitter" class="text-slate-400 hover:text-teal-600 transition-colors">{ICONS["twitter"]}</a>')
    if member.get('linkedin'):
        href = html.escape(str(member["linkedin"]), quote=True)
        links.append(f'<a href="{href}" target="_blank" rel="noopener noreferrer" aria-label="LinkedIn" class="text-slate-400 hover:text-blue-700 transition-colors">{ICONS["linkedin"]}</a>')
    if member.get('website'):
        href = html.escape(str(member["website"]), quote=True)
        links.append(f'<a href="{href}" target="_blank" rel="noopener noreferrer" aria-label="Website" class="text-slate-400 hover:text-slate-800 transition-colors">{ICONS["globe"]}</a>')
    email = str(member.get('email') or '').strip()
    if email and email.lower() != 'nan' and '@' in email:
        href = html.escape(email, quote=True)
        links.append(f'<a href="mailto:{href}" aria-label="Email" class="text-slate-400 hover:text-slate-800 transition-colors">{ICONS["mail"]}</a>')
    return "".join(links)

def normalize_website_url(url):
    if not url or not isinstance(url, str):
        return ""
    url = url.strip()
    if url.lower() == "nan":
        return ""
    if "@" in url and not url.startswith("http"):
        return ""
    if not url.startswith("http://") and not url.startswith("https://"):
        return f"https://{url}"
    return url

def render_title_card(name, color, has_members):
    """Team title tile (the coloured anchor each team's connecting bar runs from)."""
    return TEAM_TITLE_CARD_TEMPLATE.format(
        name=name,
        color=color,
        extend=BAR_EXTEND if has_members else "0px",
    ).strip()

def render_member_card(member_id, name, role, img_content, color=None, is_last=False):
    """Member tile. With a colour it carries the team's connecting bar; without, it is plain
    (used by sections that have no team titles, e.g. Steering & Guidance)."""
    safe_id = html.escape(str(member_id), quote=True)
    safe_name = html.escape(str(name))
    safe_role = html.escape(str(role))
    if color is None:
        return MEMBER_CARD_PLAIN_TEMPLATE.format(
            id=safe_id, name=safe_name, role=safe_role, img_content=img_content
        ).strip()
    return MEMBER_CARD_TEMPLATE.format(
        id=safe_id,
        name=safe_name,
        role=safe_role,
        img_content=img_content,
        color=html.escape(str(color), quote=True),
        extend="0px" if is_last else BAR_EXTEND,
    ).strip()

def render_card_image(img_url, initials):
    """Card portrait or initials placeholder (phrasing content inside <button>).
    Uses alt="" because the person's name is rendered right inside the same button."""
    if img_url:
        return f'<img src="{html.escape(str(img_url), quote=True)}" alt="" class="sc-card-img" />'
    return f'<span class="sc-placeholder" aria-hidden="true">{html.escape(str(initials))}</span>'


def render_modal_image(img_url, initials):
    """Modal portrait or initials placeholder. Uses alt="" because the modal's <h3> names the person."""
    if img_url:
        return f'<img src="{html.escape(str(img_url), quote=True)}" alt="" />'
    return f'<span aria-hidden="true" style="font-size: 2rem; color: #94a3b8; font-weight: 600;">{html.escape(str(initials))}</span>'


def render_modal(member_id, name, role, bio, img_content_large, social_links=""):
    """Profile modal dialog for one steering committee member."""
    return MODAL_TEMPLATE.format(
        id=html.escape(str(member_id), quote=True),
        name=html.escape(str(name)),
        role=html.escape(str(role)),
        bio_block=render_bio(bio),
        img_content_large=img_content_large,
        social_links=social_links,
    ).strip()

def main():
    print("=" * 60)
    print("Generating Steering Committee Page (Static HTML)")
    print("=" * 60)

    # Download CSVs
    print("\\n[1/5] Downloading data from Google Sheets...")
    try:
        sc_df = pd.read_csv(SC_CSV_URL)
        personal_df = pd.read_csv(PERSONAL_CSV_URL)
        fallback_df = pd.read_csv(PERSONAL_FALLBACK_CSV_URL)
        print(f"✓ Downloaded steering committee data ({len(sc_df)} rows)")
        print(f"✓ Downloaded personal details data ({len(personal_df)} rows)")
        print(f"✓ Downloaded fallback details data ({len(fallback_df)} rows)")
    except Exception as e:
        print(f"✗ Failed to download CSVs: {e}")
        return

    # Clean and prepare steering committee data
    print("\\n[2/5] Preparing data...")
    sc_df = sc_df[sc_df['Persons Invited'].notna()]
    sc_df = sc_df[sc_df['Persons Invited'].astype(str).str.strip() != '']
    
    # Create a mapping for personal details
    personal_dict = {}

    def add_personal_entry(row, target, allow_overwrite=False):
        full_name = row.get('Full Name (incl academic title)', '')
        if pd.isna(full_name) or str(full_name).strip() == '':
            return
        normalized = match_key(str(full_name))
        if not allow_overwrite and normalized in target:
            return
        target[normalized] = {
            'Full Name': full_name,
            'ORCiD': row.get('ORCiD', ''),
            'Email': row.get('Email address (if you are happy to share one in public)', ''),
            'Weblink': row.get('Professional Weblink (e.g., institutional profile, Google Scholar, personal webpage)', ''),
            'Photo URL': row.get('Professional Headshot (for website)', ''),
            'Bio': row.get('Your bio (approximately 150 words)', '')
        }

    for _, row in personal_df.iterrows():
        add_personal_entry(row, personal_dict, allow_overwrite=True)

    # Fallback sheet with minimal fields (links + headshots) to cover missing responses
    if 'fallback_df' in locals():
        for _, row in fallback_df.iterrows():
            add_personal_entry(row, personal_dict, allow_overwrite=False)

    print(f"✓ Prepared personal details index with {len(personal_dict)} entries")

    # Create output directories
    print("\\n[3/5] Creating directories...")
    AUTHORS_DIR.mkdir(parents=True, exist_ok=True)
    SC_PAGE_DIR.mkdir(parents=True, exist_ok=True)
    STATIC_IMG_DIR.mkdir(parents=True, exist_ok=True)
    (REPO_ROOT / "static" / "css").mkdir(parents=True, exist_ok=True) # Ensure CSS dir exists
    print(f"✓ Created output directories")

    # Clean up old widget files
    print("\\n[3.5/5] Cleaning up old widget files...")
    for widget_file in SC_PAGE_DIR.glob("people_*.md"):
        widget_file.unlink()
    print(f"✓ Cleaned up old widget files")

    # Process members and build data structure
    print("\\n[4/5] Processing members and building data structure...")

    # Initialize data structure for the main categories
    categories = {
        "strategic": {"teams": {}, "order": []},
        "operations": {"teams": {}, "order": []},
        "steering": {"teams": {}, "order": []},
        "guidance": {"teams": {}, "order": []}
    }

    for idx, row in sc_df.iterrows():
        member_name = row['Persons Invited']
        role = row['Role']
        section = row['Section']
        team_name = row['Team']
        role_title = row.get('Role Title', role)
        
        # Determine Main Category
        main_category_key = CATEGORY_MAPPING.get(section, "operations") # Default to operations if unknown
        
        # Determine Team Name
        # If team_name is missing, use Section or a default
        if pd.isna(team_name) or str(team_name).strip() == "":
            team_name = section if pd.notna(section) else "General"

        # Try to find matching personal details
        normalized_member = match_key(member_name)
        personal_data = personal_dict.get(normalized_member)
        personal_name = member_name

        if personal_data is not None:
            personal_name = personal_data['Full Name']
        else:
            # A wrong match gives this member another person's bio, photo and email. In the
            # Nov 2026 sheets, spelling variants of one person score >= 0.80 and different
            # people <= 0.62 (Tom Heyman vs Thomas Rhys Evan), so 0.75 keeps both margins.
            matching_name = find_match(member_name, personal_dict.keys(), threshold=0.75)
            if matching_name:
                personal_data = personal_dict[matching_name]
                personal_name = personal_data['Full Name']

        # Handle image
        img_url = ""
        bare_name = strip_title(display_name(personal_name))
        sanitized_name = (
            find_existing_author_dir(personal_name, AUTHORS_DIR)
            or find_existing_author_dir(bare_name, AUTHORS_DIR)
            or sanitize_filename(bare_name)
        )
        author_dir = AUTHORS_DIR / sanitized_name
        author_dir.mkdir(parents=True, exist_ok=True)
        avatar_path = author_dir / "avatar.webp"
        
        if personal_data and personal_data.get('Photo URL') and pd.notna(personal_data['Photo URL']):
             if not avatar_path.exists():
                raw_photo_url = str(personal_data['Photo URL']).strip()
                download_url = get_google_drive_download_url(raw_photo_url) or raw_photo_url
                download_image(download_url, avatar_path)
        
        if avatar_path.exists():
            img_url = f"/authors/{sanitized_name}/avatar.webp"

        # Build member object
        bio_text = ""
        if personal_data and personal_data.get('Bio'):
            bio_text = str(personal_data.get('Bio')).strip()
            if bio_text.lower() == 'nan':
                bio_text = ""
        
        shown_name = display_name(personal_name)
        member_obj = {
            "id": sanitized_name,
            "name": shown_name,
            "role": role if pd.notna(role) else "",
            "role_title": role_title if pd.notna(role_title) else (role if pd.notna(role) else ""),
            "imgUrl": img_url,
            "initials": get_initials(strip_title(shown_name)),
            "bio": bio_text,
            "email": personal_data.get('Email', '') if personal_data else '',
            "website": normalize_website_url(personal_data.get('Weblink', '') if personal_data else ''),
            "twitter": "", 
            "linkedin": "" 
        }
        
        # Add to appropriate category and team
        if team_name not in categories[main_category_key]["teams"]:
             categories[main_category_key]["teams"][team_name] = []
             categories[main_category_key]["order"].append(team_name)
        
        categories[main_category_key]["teams"][team_name].append(member_obj)

    print(f"✓ Built data structure")

    # Generate HTML
    print("\\n[5/5] Generating HTML...")
    
    content_html = ""
    modals_html = ""

    # Order of categories
    cat_order = ["strategic", "operations", "steering", "guidance"]
    categories_with_team_titles = {"strategic", "operations"}

    # Some people hold more than one role (e.g. an Ethics & Inclusion advisor who is
    # also the Ombuds) and appear as separate rows in the sheet. Give each occurrence
    # a distinct DOM id so its card links to its own modal instead of two cards sharing
    # one id (only the first would ever open, per getElementById semantics).
    seen_ids = {}

    for cat_key in cat_order:
        cat_data = categories[cat_key]
        cat_details = CATEGORY_DETAILS[cat_key]
        
        cards_html = ""
        has_team_titles = cat_key in categories_with_team_titles

        # Keep teams in CSV order (insertion order)
        for team_index, team_name in enumerate(cat_data["order"]):
            members = cat_data["teams"][team_name]

            # Only Strategic and Operations display team title cards (and the connecting
            # bars that group each team); Steering and Guidance list members directly.
            team_color = TEAM_COLORS[team_index % len(TEAM_COLORS)] if has_team_titles else None

            if has_team_titles:
                cards_html += render_title_card(team_name, team_color, has_members=bool(members))

            # Member Cards
            for member_index, member in enumerate(members):
                base_id = member["id"]
                occurrence = seen_ids.get(base_id, 0) + 1
                seen_ids[base_id] = occurrence
                render_id = base_id if occurrence == 1 else f"{base_id}-{occurrence}"

                img_content = render_card_image(member["imgUrl"], member["initials"])

                cards_html += render_member_card(
                    render_id, member["name"], member["role"], img_content,
                    color=team_color,
                    is_last=(member_index == len(members) - 1),
                )

                # Generate Modal for this member
                img_content_large = render_modal_image(member["imgUrl"], member["initials"])

                modals_html += render_modal(
                    render_id,
                    member["name"],
                    member["role_title"] or member["role"],
                    member["bio"],
                    img_content_large,
                    social_links=generate_social_links(member),
                )

        content_html += SECTION_TEMPLATE.format(
            type=cat_key,
            title=cat_details["title"],
            description=cat_details["description"],
            icon=cat_details["icon"],
            cards=cards_html
        ).strip()

    # Assemble full page
    # IMPORTANT: We must not indent the HTML content when inserting it into the template
    full_html = PAGE_TEMPLATE.replace("__CONTENT__", content_html).replace("__MODALS__", modals_html)
    
    # Add Frontmatter and wrap in rawhtml shortcode to prevent Hugo escaping
    full_content = f"""---
title: Steering Committee
summary: "The people who lead, run and advise FORRT, by role."
type: page
layout: single
---

{{{{< rawhtml >}}}}
{full_html}
{{{{< /rawhtml >}}}}
"""

    # Write to file
    index_file = SC_PAGE_DIR / "index.md"
    with open(index_file, 'w', encoding='utf-8') as f:
        f.write(full_content)

    print(f"✓ Created steering committee page: {index_file}")
    
    print("\\n" + "=" * 60)
    print("✓ Successfully generated steering committee page!")
    print("=" * 60)

if __name__ == "__main__":
    main()

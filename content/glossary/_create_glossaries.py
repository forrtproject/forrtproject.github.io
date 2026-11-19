"""Generate the glossary term pages from the Glossary Google Sheet.

Source: the Glossary sheet (DEFAULT_SHEET_ID / DEFAULT_GID; override with the
GLOSSARY_SHEET_ID and GLOSSARY_SHEET_GID environment variables). Each `XX_` column
prefix is a language, mapped to a folder by `language_map`.

Related terms come from the sheet's `related_terms` tab (one row per term and
related name) and other names from `related_terms_linking` (RELATED_GID and
LINKING_GID; override with GLOSSARY_RELATED_GID and GLOSSARY_LINKING_GID);
scripts/glossary_related.py resolves them. The old `Related_terms`
column on the main tab is no longer read.

Writes content/glossary/{english,german,arabic,chinese,turkish}/*.md (each folder's
hand-written _index.md is kept) and _glossaries.json, writes missing_references.txt
when a term cites a reference missing from apa_lookup.json, and rewrites the
`$allLanguages` line in layouts/glossary/single.html. Fix a term in the sheet, then re-run; a hand edit to a
term page is lost on the next run. Each page keeps its `lastmod` while its content is
unchanged (see scripts/generated_lastmod.py).

The term pages are committed. In CI they are regenerated only by a manual
data-processing.yml dispatch with `regenerate_glossary`, which opens a PR.

Usage (from the repository root):
    python3 content/glossary/_create_glossaries.py
"""
import requests
import re
import json
import pandas as pd
import os
import sys
import unicodedata
from io import StringIO
from pathlib import Path
from pypinyin import lazy_pinyin, Style

script_dir = os.path.dirname(os.path.abspath(__file__))

sys.path.insert(0, str(Path(script_dir).resolve().parents[1] / 'scripts'))
from generated_lastmod import load_previous, resolve_lastmod, git_commit_dates
from glossary_related import build_related, build_also_known_as
language_map = {
    'EN': 'english',
    'AR': 'arabic',
    'BG': 'bulgarian',
    'CN': 'chinese',
    'DE': 'german',
    'TR': 'turkish',
}

# Configuration
DEFAULT_SHEET_ID = '1IelzKlB7_UmnwbqgpEZnkFubB0ks-qFaIxhqEJGBH2g'
DEFAULT_GID = '955789150'
RELATED_GID = '797603478'   # tab related_terms: term | related
LINKING_GID = '1822900481'  # tab related_terms_linking: name | term | type | show_as_aka
sheet_id = os.getenv('GLOSSARY_SHEET_ID', DEFAULT_SHEET_ID)
gid = os.getenv('GLOSSARY_SHEET_GID', DEFAULT_GID)


def fetch_tab(tab_gid, **read_csv_args):
    url = f'https://docs.google.com/spreadsheets/d/{sheet_id}/export?format=csv&gid={tab_gid}'
    response = requests.get(url)
    response.raise_for_status()
    response.encoding = 'utf-8'
    return pd.read_csv(StringIO(response.text), **read_csv_args)


df = fetch_tab(gid)

# Read every cell as text: a related name such as "NA" or "None" must not become empty.
def fetch_rows(tab_gid, columns):
    tab = fetch_tab(tab_gid, dtype=str, keep_default_na=False)
    missing = [c for c in columns if c not in tab.columns]
    if missing:
        raise SystemExit(f"Glossary sheet tab gid={tab_gid} lacks columns {missing}")
    return tab.to_dict('records')

en_titles = [t.strip() for t in df['EN_title'].dropna().astype(str) if t.strip()]
linking_rows = fetch_rows(os.getenv('GLOSSARY_LINKING_GID', LINKING_GID), ['name', 'term', 'show_as_aka'])
related_by_term, related_warnings = build_related(
    fetch_rows(os.getenv('GLOSSARY_RELATED_GID', RELATED_GID), ['term', 'related']), linking_rows, en_titles)
also_known_as = build_also_known_as(linking_rows, en_titles)
for warning in related_warnings:
    print(f"Warning: {warning}")

# Extract unique language codes from column names
language_prefixes = set()
for col in df.columns:
    match = re.match(r'^([A-Z]{2})_', col)
    if match:
        language_prefixes.add(match.group(1))

languages = sorted(language_prefixes)
print(f"\nDetected {len(languages)} languages: {languages}")

# Load APA lookup
try:
    with open(os.path.join(script_dir, 'apa_lookup.json'), 'r', encoding='utf-8') as f:
        apa_lookup = json.load(f)
except FileNotFoundError:
    print("Warning: apa_lookup.json not found. References will not be formatted.")
    apa_lookup = {}

# Earlier URL slugs of terms whose title changed, keyed by language and English
# title. Page addresses are built from titles, so renaming a term moves its page.
with open(os.path.join(script_dir, '_renamed_terms.json'), 'r', encoding='utf-8') as f:
    renamed_terms = json.load(f)

def process_references(references_text, apa_lookup, missing_refs_log=None, context=""):
    """Convert citation keys to APA format using the lookup"""
    if not references_text:
        return []

    # Capture the key lazily up to the closing (optionally backslash-escaped) bracket,
    # so keys with escaped characters survive — notably escaped underscores in pandoc
    # citekeys (e.g. \[@R\_Core\_Team2020\]), which the old [^\\]+ class truncated at the
    # first backslash. The backslashes are unescaped out of each captured key below.
    citation_pattern = r'\\?\[@(.+?)\\?\]'
    matches = re.findall(citation_pattern, references_text)

    formatted_refs = []
    for match in matches:
        # Clean the key: remove markdown formatting, trailing punctuation, etc.
        key = match.strip()
        original_key = key  # Keep for logging

        # Unescape backslash escapes (e.g. \_ -> _) so the key matches apa_lookup
        key = re.sub(r'\\(.)', r'\1', key)

        # Remove markdown formatting
        key = re.sub(r'^\*+|\*+$', '', key)  # Remove leading/trailing asterisks
        key = re.sub(r'^_+|_+$', '', key)    # Remove leading/trailing underscores

        # Remove trailing punctuation
        key = re.sub(r'[,;:]+$', '', key)

        # Remove trailing digits that look like typos (e.g., "Pownall20210" -> "Pownall2021")
        key = re.sub(r'(\d{4})0+$', r'\1', key)

        if key in apa_lookup:
            formatted_refs.append(apa_lookup[key])
        else:
            # Try case-insensitive match
            key_lower = key.lower()
            ci_match = next((k for k in apa_lookup if k.lower() == key_lower), None)
            if ci_match:
                formatted_refs.append(apa_lookup[ci_match])
            else:
                # Log missing reference but don't include in output
                if missing_refs_log is not None:
                    missing_refs_log.add(original_key)
                print(f"Warning: Missing reference key '{original_key}' (cleaned: '{key}') - skipping")

    # A bare URL (or markdown link) is a valid reference type — keep any that remain
    # in the residual rather than dropping them, unless the URL is already part of a
    # resolved citation. Bare URLs are wrapped as markdown links so Hugo renders them.
    residual = re.sub(citation_pattern, '', references_text)
    md_links = re.findall(r'\[[^\]]*\]\(https?://[^)]+\)', residual)
    leftover = residual
    for link in md_links:
        leftover = leftover.replace(link, ' ', 1)
    bare_urls = re.findall(r'(?:https?://|www\.)[^\s,;)\]]+', leftover)

    def _url_of(link):
        m = re.search(r'\((https?://[^)]+)\)', link)
        return (m.group(1) if m else link).rstrip('.,;)')

    for link in md_links:
        if not any(_url_of(link) in ref for ref in formatted_refs):
            formatted_refs.append(link)
    for url in bare_urls:
        url = url.rstrip('.,;)')
        if not any(url in ref for ref in formatted_refs):
            formatted_refs.append(f'[{url}]({url})')

    # Whatever is left once citekeys and URLs are removed is genuine free-text that the
    # pipeline can't resolve — surface it so it can be turned into a citekey.
    for url in bare_urls:
        leftover = leftover.replace(url, ' ', 1)
    if re.search(r'[A-Za-z0-9@]', leftover):
        where = f" in {context}" if context else ""
        print(f"Warning: unresolved free-text reference{where} (needs a citekey): {leftover.strip(' ,;.')!r}")

    return list(dict.fromkeys(formatted_refs))

def fix_bare_urls_in_parens(text):
    """Convert bare URLs inside parentheses to markdown links.

    Hugo's auto-linker treats (https://url.com) as a link to https://url.com)
    — including the closing paren — which generates a broken %29 URL.
    Wrapping the URL as [url](url) makes Hugo recognise it as a markdown
    link so the ) is treated as closing punctuation, not part of the URL.

    Skips URLs that are already inside a markdown link ([text](url)).
    """
    # Match ( optional-prefix https://url ) but only when ( is NOT preceded by ]
    # (which would mean it's already the URL part of [text](url)). The URL char
    # class also excludes [ ] ( so the match can't run across an existing
    # markdown link ([text](url)) and double-wrap it.
    def _replace(m):
        prefix = m.group(1) or ''
        url = m.group(2)
        return f'({prefix}[{url}]({url}))'

    return re.sub(r'(?<!\])\(([^()]*?)(https?://[^\s)\]\[(]+)\)', _replace, text)


def safe_get(row, column, default=""):
    """Safely get a value from a pandas Series row"""
    try:
        if column in row.index and pd.notna(row[column]):
            return str(row[column]).strip()
        return default
    except Exception:
        return default

def sort_key_for_language(title, language_code):
    """Generate a sort key that handles language-specific character ordering."""
    key = title.lower()
    if language_code == 'TR':
        # Turkish alphabet order: ... c ç d ... g ğ h i ı j ... o ö p ... s ş t u ü v ...
        # Map special chars so they sort just after their base char
        key = key.replace('ç', 'cz').replace('ğ', 'gz').replace('ı', 'iz')
        key = key.replace('ö', 'oz').replace('ş', 'sz').replace('ü', 'uz')
    elif language_code == 'CN':
        # Chinese audiences expect pinyin sort order. Sort by the Chinese part
        # only (before the optional " [English Title]" suffix); pypinyin passes
        # latin characters through, so titles that have no Chinese form still
        # sort sensibly. Strip leading non-alphanumeric chars so titles that
        # open with punctuation (e.g. "兄弟"… or 《…》) sort by their first
        # real character's pinyin instead of jumping to the top of the list.
        chinese_part = title.split(" [")[0]
        key = "".join(lazy_pinyin(chinese_part, style=Style.NORMAL)).lower()
        key = re.sub(r'^[^\w]+', '', key)
    return key


def clean_filename(title, max_length=200, strip_trailing=True):
    """Clean title for use as filename.

    Trailing underscores (from a closing bracket) are stripped since #1093. Pages
    generated before then kept them; strip_trailing=False gives that older name.
    """
    # Extract main title (before English title in square brackets)
    file_name = title.split(" [")[0].strip()
    # Replace spaces and special characters
    file_name = re.sub(r'[^\w\s]', '_', file_name.replace(" ", "_"))
    # Convert to lowercase and clean up multiple underscores
    file_name = file_name.lower().strip().replace("__", "_")
    # Truncate to avoid filesystem limits
    if len(file_name) > max_length:
        file_name = file_name[:max_length].rstrip("_")
    # Filesystem limits count UTF-8 bytes; long Cyrillic titles use two bytes
    # per character. Leave room for the .md suffix.
    while len(file_name.encode('utf-8')) > 240:
        file_name = file_name[:-1]
    return file_name.rstrip('_') if strip_trailing else file_name


def url_slug(file_name):
    """The address Hugo gives a page file: it drops combining marks (e.g. Arabic hamza)."""
    return ''.join(c for c in unicodedata.normalize('NFD', file_name) if unicodedata.category(c) != 'Mn')

# Process languages
formatted_data = {}
languages_to_process = [lang for lang in languages if lang in language_map]
# Allow a new translation to be released without regenerating other languages.
requested_languages = os.getenv('GLOSSARY_LANGUAGES', '').upper().split()
if requested_languages:
    unknown = set(requested_languages) - set(languages_to_process)
    if unknown:
        raise ValueError(f'Unknown or unavailable glossary languages: {sorted(unknown)}')
    languages_to_process = [lang for lang in languages_to_process if lang in requested_languages]
missing_refs = set()  # Track missing references

for language_code in languages_to_process:
    print(f"Processing language: {language_code}")
    
    language_name = language_map.get(language_code, language_code.lower())
    
    # Get relevant columns
    language_columns = [col for col in df.columns if col.startswith(f'{language_code}_')]
    common_columns = [
        'Reference', 
        'Originally drafted by', 
        'Drafted by',
        'Reviewed (or Edited) by',
    ]
    relevant_columns = list(set(common_columns + language_columns + (["EN_title"] if language_code != 'EN' else [])))
    
    language_df = df[relevant_columns].copy()
    language_entries = []
    
    for _, row in language_df.iterrows():
        en_title = safe_get(row, "EN_title")
        if not en_title:  # Skip empty titles
            continue

        # Bulgarian entries without the translators' publishing approval stay
        # in the master sheet with BG_hide set until that approval is recorded.
        if language_code == 'BG' and safe_get(row, 'BG_hide').lower() == 'true':
            continue

        definition = safe_get(row, f"{language_code}_definition" if language_code == "EN" else f"{language_code}_def")
        if not definition:
            continue

        # Generate title based on language
        if language_code == 'EN':
            title = en_title
        else:
            localized_title = safe_get(row, f"{language_code}_title")
            if localized_title:
                # Check if all English title words are already in the localized title
                en_words = set(re.sub(r'[^\w\s]', '', en_title).lower().split())
                local_words = set(re.sub(r'[^\w\s]', '', localized_title).lower().split())
                if en_words <= local_words:
                    title = localized_title
                else:
                    title = f"{localized_title} [{en_title}]"
            else:
                title = en_title

        # Keep statistical emphasis for rendering without putting Markdown
        # markers in page names, sorting or structured-data titles.
        display_title = None
        if language_code == 'BG' and '*p*' in title:
            display_title = title
            title = title.replace('*p*', 'p')

        # Process references: always combine the generic shared column with any
        # language-specific column (e.g. BG_refs), generic first. Both use
        # the same [@citekey] format resolved via apa_lookup; dedupe across them.
        processed_references = process_references(safe_get(row, "Reference"), apa_lookup, missing_refs, context=f"{title} (Reference)")
        lang_refs = process_references(safe_get(row, f"{language_code}_refs"), apa_lookup, missing_refs, context=f"{title} ({language_code}_refs)")
        processed_references = list(dict.fromkeys(processed_references + lang_refs))

        # Build entry
        definition = fix_bare_urls_in_parens(definition)

        entry = {
            "type": "glossary",
            # The English name of the concept, emitted for every language. The
            # five glossaries are parallel content directories rather than Hugo
            # language sites, so `.Translations` is empty for them; grouping on
            # `en_title` is what lets `partials/functions/glossary_translations.html`
            # reconstruct the translation sets and emit hreflang.
            "en_title": en_title,
            "title": title,
            "sort_key": sort_key_for_language(title, language_code),
            "definition": definition,
            "related_terms": related_by_term.get(en_title, []),
            "references": processed_references,
            "drafted_by": [safe_get(row, "Originally drafted by") or safe_get(row, "Drafted by")] if (safe_get(row, "Originally drafted by") or safe_get(row, "Drafted by")) else [],
            "reviewed_by": list(dict.fromkeys(safe_get(row, "Reviewed (or Edited) by").replace("Reviewed (or Edited) by : ", "").split("; "))) if safe_get(row, "Reviewed (or Edited) by") else [],
            "alt_related_terms": [None],
            "language": language_name
        }

        # Preserve the translators' related-term wording and punctuation. Some
        # lists mix English and Bulgarian, so splitting on commas is unsafe.
        if language_code == 'BG':
            entry['related_terms'] = []
            entry['reviewed_by'] = [name for name in entry['reviewed_by'] if name.strip()]
            if display_title:
                entry['display_title'] = display_title
            related_text = safe_get(row, 'BG_rel')
            if related_text:
                entry['related_terms_text'] = related_text

        # Add translation credits for non-English entries
        if language_code != 'EN':
            transl_col = f"{language_code}_transl"
            review_col = f"{language_code}_review"
            transl_val = safe_get(row, transl_col)
            review_val = safe_get(row, review_col)
            if transl_val:
                entry["translated_by"] = [name.strip() for name in re.split(r'[,;]', transl_val) if name.strip()]
            if review_val:
                entry["translation_reviewed_by"] = [name.strip() for name in re.split(r'[,;]', review_val) if name.strip()]

        # Other names for the term (English only; they are English names)
        if language_code == "EN" and also_known_as.get(en_title):
            entry["also_known_as"] = also_known_as[en_title]

        # English pages also answer at the short address used before languages existed
        aliases = []
        if language_code == "EN":
            aliases.append("/glossary/" + clean_filename(title))

        # Keep the old addresses working: the name with a trailing underscore that
        # pages had before #1093, and earlier slugs of renamed terms
        legacy = clean_filename(title, strip_trailing=False)
        if legacy != clean_filename(title):
            aliases.append(f"/glossary/{language_name}/{url_slug(legacy)}")
            if language_code == "EN":
                aliases.append("/glossary/" + legacy)
        old_slugs = renamed_terms.get(language_name, {}).get(en_title) or []
        aliases += [f"/glossary/{language_name}/{slug}" for slug in old_slugs]
        if aliases:
            entry["aliases"] = aliases

        language_entries.append(entry)
    
    formatted_data[language_name] = language_entries
    print(f"Created {len(language_entries)} entries for {language_name}")

# Create markdown files
for language_name, entries in formatted_data.items():
    language_dir = os.path.join(script_dir, language_name)

    # Read the previous entries before deleting them, so each term can keep its
    # `lastmod` for as long as its content is unchanged. Commit dates are
    # collected in one pass up front; they only bootstrap entries written
    # before `lastmod` existed.
    previous_entries = load_previous(language_dir)
    commit_dates = git_commit_dates(language_dir)

    # Remove existing glossary entry files to ensure deleted entries don't persist
    # Preserve _index.md files as they are not regenerated
    if os.path.exists(language_dir):
        for existing_file in os.listdir(language_dir):
            if existing_file != '_index.md' and existing_file.endswith('.md'):
                file_path_to_remove = os.path.join(language_dir, existing_file)
                os.remove(file_path_to_remove)
    else:
        os.makedirs(language_dir)
    
    print(f"Creating {len(entries)} markdown files for {language_name}")
    
    for entry in entries:
        file_name = clean_filename(entry['title'])
        file_path = os.path.join(language_dir, file_name + ".md")

        entry["lastmod"] = resolve_lastmod(
            entry,
            previous_entries.get(file_name + ".md")
            or previous_entries.get(clean_filename(entry['title'], strip_trailing=False) + ".md"),
            lambda: commit_dates.get(file_name + ".md"),
        )

        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(entry, f, ensure_ascii=False, indent=4)

print("Markdown files successfully generated.")

# Save combined JSON
merged_data = [{language: entries} for language, entries in formatted_data.items()]
output_file = os.path.join(script_dir, '_glossaries.json')
if requested_languages:
    with open(output_file, encoding='utf-8') as f:
        previous_data = json.load(f)
    replaced = set(formatted_data)
    merged_data = [item for item in previous_data if not replaced.intersection(item)] + merged_data
    language_codes = {name: code for code, name in language_map.items()}
    merged_data.sort(key=lambda item: language_codes[next(iter(item))])
with open(output_file, 'w') as outfile:
    json.dump(merged_data, outfile, ensure_ascii=False, indent=4)

# Update Hugo template
languages_as_string = " ".join([f'"{lang}"' for lang in sorted(language_map.values())])  
language_slice = "{{ $allLanguages := slice " + languages_as_string + " }}"
partials_file_path = os.path.join(script_dir, "../../layouts/glossary/single.html")

if os.path.exists(partials_file_path):
    with open(partials_file_path, 'r', encoding='utf-8') as file:
        content = file.readlines()
    
    updated_content = []
    for line in content:
        if line.strip().startswith('{{ $allLanguages := slice'):
            updated_content.append(language_slice + '\n')
        else:
            updated_content.append(line)

    with open(partials_file_path, 'w', encoding='utf-8') as file:
        file.writelines(updated_content)

    print(f"Updated {partials_file_path} with languages: {', '.join(sorted(language_map.values()))}")
else:
    print(f"File not found: {partials_file_path}")

# Report missing references. The file lists only this run's misses, so a run without any removes it.
missing_refs_file = os.path.join(script_dir, 'missing_references.txt')
if missing_refs:
    print(f"Missing reference keys found: {len(missing_refs)}")
    print("Missing keys:", sorted(missing_refs))

    # Save missing references for GitHub Actions
    with open(missing_refs_file, 'w') as f:
        f.write("Missing Reference Keys:\n")
        f.write("======================\n\n")
        for ref in sorted(missing_refs):
            f.write(f"- {ref}\n")
    print(f"Missing references logged to: {missing_refs_file}")
else:
    print("All references found in lookup!")
    if os.path.exists(missing_refs_file):
        os.remove(missing_refs_file)

print("Data successfully processed.")

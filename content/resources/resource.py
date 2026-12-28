"""Generate content/curated_resources/*.md from the FORRT Database 2.0 Google Sheet.

!! content/curated_resources/ IS GENERATED — DO NOT EDIT THOSE FILES DIRECTLY !!

    One markdown file per sheet row, rewritten from scratch on every daily
    data-processing run. The result ships in `data-artifact`, which deploy.yaml
    unpacks over the checkout (path: ".") before Hugo builds, so edits committed to
    these files are overwritten at build time even though nothing bot-commits to main.
    Only `_index.md` is preserved.

    To fix a resource's link, edit the URL cell in the published sheet
    (gid=1924034107) — see SOURCE_URL below. There is no override or patch file.

    This has been done correctly at least once: the archive.org replacements from
    PR #838 survive because the sheet cells were updated to match. The glossary
    equivalents were not, and reverted on the next build.

    Rows submitted before the cutoff (APPROVAL_START) are
    published unless marked in "Exclude". Later rows, and rows without a
    readable Timestamp, are published only once a curator marks them TRUE in
    "Approved". Exclude always wins.
"""

import html
import html.entities
import json
import os
import re
import sys
from collections import Counter
from pathlib import Path

import pandas as pd
from dateutil import parser as date_parser

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'scripts'))
from generated_lastmod import load_previous, resolve_lastmod


def previous_directory(fpath: Path) -> Path:
    """Where the previous run's files are.

    The daily workflow points CURATED_PREVIOUS_DIR at a checkout of the
    `build-resources` branch, which holds the last generated state. Without it
    (local runs, or a missing branch) the checkout's own seed copy is used.
    """
    env_dir = os.environ.get('CURATED_PREVIOUS_DIR')
    if env_dir and Path(env_dir).is_dir():
        return Path(env_dir)
    return fpath


def submission_date(timestamp) -> str:
    """Sheet submission date as YYYY-MM-DD, or None if it cannot be parsed.

    Used as the `lastmod` for entries carried over from before this key
    existed. The sheet mixes ISO and US month-first formats.
    """
    if not timestamp or not isinstance(timestamp, str):
        return None
    try:
        return date_parser.parse(timestamp).strftime('%Y-%m-%d')
    except (ValueError, OverflowError):
        return None


## Function definition

def import_data(url: str):
    return pd.read_csv(url)


def flag_column(df, name):
    """The column whose stripped, lower-cased header is `name`, or None."""
    return next((c for c in df.columns if c.strip().lower() == name), None)


def drop_excluded(df):
    '''
    Remove rows flagged for exclusion via the first "Exclude" column in the
    source sheet. A truthy marker marks the row for removal so the resource
    file is not regenerated; blank cells are kept. Returns the DataFrame
    without the Exclude column.
    '''
    exclude_col = flag_column(df, 'exclude')
    if exclude_col is None:
        return df

    truthy = {'true', '1', 'yes', 'y', 'x'}
    flag = df[exclude_col].fillna('').astype(str).str.strip().str.lower()
    keep = ~flag.isin(truthy)
    return df[keep].drop(columns=[exclude_col]).reset_index(drop=True)


# First day on which new submissions need a curator's approval.
APPROVAL_START = '2026-10-06'


class ApprovalCheckError(Exception):
    """The sheet cannot be checked for approval, so nothing is rewritten."""


def hold_unapproved(df):
    '''
    Keep rows submitted before APPROVAL_START and rows marked in "Approved";
    hold the rest. A missing Approved column approves nothing. The column is
    dropped so it does not reach the generated files, where an extra key
    would reset every resource's `lastmod`.

    Raises if no row predates APPROVAL_START (for instance a missing or
    reformatted Timestamp column), as that would unpublish every resource.
    '''
    timestamp_col = flag_column(df, 'timestamp')
    if timestamp_col is None:
        raise ApprovalCheckError('the sheet has no "Timestamp" column')
    legacy = df[timestamp_col].map(
        lambda t: (submission_date(t) or APPROVAL_START) < APPROVAL_START)
    if not legacy.any():
        raise ApprovalCheckError(f'no row has a Timestamp before {APPROVAL_START}')

    approved_col = flag_column(df, 'approved')
    if approved_col is None:
        keep = legacy
    else:
        approved = df[approved_col].astype(str).str.strip().str.lower().eq('true')
        keep = legacy | approved
        df = df.drop(columns=[approved_col])
    print(f'Holding {int((~keep).sum())} rows awaiting approval.')
    return df[keep].reset_index(drop=True)


def keep_previous_files(fpath: Path):
    """Put the previous run's files back after a failed approval check.

    Otherwise the daily workflow would publish the checkout's seed copy,
    which lags the sheet. Local runs have no previous directory and leave
    the checkout as it is.
    """
    previous = previous_directory(fpath)
    saved = [path for path in previous.glob('*.md') if path.name != '_index.md']
    # A snapshot containing only the index represents an empty collection.
    if previous == fpath or (not saved and not (previous / '_index.md').is_file()):
        return
    for path in fpath.glob('*.md'):
        if path.name != '_index.md':
            path.unlink()
    for path in saved:
        (fpath / path.name).write_bytes(path.read_bytes())


def wrangle_data(df):
    '''
    Standardize column names
    '''
    df.columns = df.columns.str.lower()
    df.rename(columns = {df.columns[df.columns.str.contains(pat = 'provider')][0]: "creators",
                            df.columns[df.columns.str.contains(pat = 'url')][0]: 'link_to_resource',
                            df.columns[df.columns.str.contains(pat = 'material type')][0]: 'material_type',
                            df.columns[df.columns.str.contains(pat = 'education level')][0]: 'education_level',
                            df.columns[df.columns.str.contains(pat = 'conditions of use')][0]: 'conditions_of_use',
                            df.columns[df.columns.str.contains(pat = 'primary user')][0]: 'primary_user',
                            df.columns[df.columns.str.contains(pat = 'subject areas')][0]: 'subject_areas',
                            df.columns[df.columns.str.contains(pat = 'clusters')][0]: 'FORRT_clusters',
                            df.columns[df.columns.str.contains(pat = 'user tags')][0]: 'tags'},
              inplace = True)
    # The form asks for the resource's own DOI in a separate question. The sheet's
    # "DOI" column only repeats a DOI found in the link, so the submitted one wins.
    # Dropping the extra column also keeps every page's lastmod unchanged.
    for column in [c for c in df.columns if c.startswith('resource doi')]:
        submitted = df.pop(column).astype(str).str.extract(r'(10\.\d{4,9}/\S+)', expand=False).str.rstrip('.,;')
        df['doi'] = submitted.fillna(df['doi'])
    df.fillna('', inplace=True)
    df['link_to_resource'] = df['link_to_resource'].astype(str).str.strip()


# Titles and abstracts pasted from publisher pages can carry HTML entities such as
# "&ldquo;". Hugo escapes the "&" again, so pages showed "&ldquo;" as text and the
# meta description failed scripts/seo_checks/description_entities.py. Only complete
# entities ending in ";" are decoded, so a bare "&" stays as it is, and a name is
# decoded only if the whole name is an HTML entity. "<" and ">" stay encoded:
# abstracts are rendered as Markdown with raw HTML allowed, so decoding them
# would turn escaped text into markup.
ENTITY = re.compile(r'&(?:#[0-9]+|#[xX][0-9a-fA-F]+|[A-Za-z][A-Za-z0-9]*);')
TEXT_COLUMNS = ['title', 'abstract', 'creators']


def decode_entity(match):
    reference = match.group(0)
    if not reference.startswith('&#') and reference[1:] not in html.entities.html5:
        return reference
    character = html.unescape(reference)
    return reference if character in ('<', '>') else character


def decode_entities(df):
    for column in TEXT_COLUMNS:
        if column in df.columns:
            df[column] = [ENTITY.sub(decode_entity, value) if isinstance(value, str) else value
                          for value in df[column].values]


# The cell is free text: commas were the documented separator, but semicolons
# are used just as often and newlines arrive with pasted text. Splitting on all
# three is what stops a list being stored as the one tag "Replication; Teaching".
TAG_SEPARATORS = re.compile(r'[,;\n]+')


def clean_tag(raw: str) -> str:
    """One tag, normalised, or '' if the value is not a term at all.

    The '&' in the trim set is for "Diversity, Equity, & Inclusion", which the
    comma split leaves as a stray "& Inclusion". Anything with no letter or
    digit is a placeholder: the sheet uses blanks, "-" and "." for "no tags".
    """
    tag = re.sub(r'\s+', ' ', raw.replace('\u00a0', ' ')).strip()
    tag = tag.lstrip('#').strip()
    tag = tag.strip(' .,;:-&')
    return tag if any(ch.isalnum() for ch in tag) else ''


def split_hashtag_run(cell: str) -> str:
    """Make "#a #b #c" separable, since a run of hashtags is a list.

    Only applied when the cell opens with '#', so an ordinary term carrying a
    number ("Issue #42") is left as one tag.
    """
    return re.sub(r'\s+#', ',#', cell) if cell.lstrip().startswith('#') else cell


def split_tags(cell: str) -> list:
    """A tag cell as a list of clean tags, de-duplicated case-insensitively.

    Case-folded because the same term is submitted in several casings; the
    first spelling wins here and `canonical_tags` settles it sheet-wide.
    """
    tags, seen = [], set()
    for tag in (clean_tag(part) for part in TAG_SEPARATORS.split(split_hashtag_run(cell))):
        if tag and tag.casefold() not in seen:
            seen.add(tag.casefold())
            tags.append(tag)
    return tags


# Longest all-caps spelling still read as an acronym. Six keeps the sheet's
# acronyms (OSF, FAIR, UNESCO) and drops its shouting (LECTURE, PSYCHOLOGY).
# Letters only, so "COVID-19" counts as five.
ACRONYM_MAX_LETTERS = 6


def is_shouted(spelling: str) -> bool:
    """Whether an all-caps spelling reads as emphasis rather than an acronym."""
    return spelling.isupper() and len([c for c in spelling if c.isalpha()]) > ACRONYM_MAX_LETTERS


# Lowercase in title case unless they open the term. Only ever used to score
# competing spellings against each other, never to rewrite a tag.
FUNCTION_WORDS = frozenset(
    'a an and as at but by for from in into nor of on or the to via vs with'.split()
)


def title_case_score(spelling: str) -> float:
    """How closely a spelling follows title case, from 0 to 1.

    Breaks the tie between "Evolution of Science" and "Evolution Of Science".
    An all-caps word counts as capitalised, so "FAIR Data" is not penalised.
    """
    words = spelling.split()
    matches = 0
    for position, word in enumerate(words):
        letters = [c for c in word if c.isalpha()]
        if not letters:
            matches += 1
        elif position and word.casefold().strip('.,:;') in FUNCTION_WORDS:
            matches += not letters[0].isupper()
        else:
            matches += letters[0].isupper()
    return matches / len(words)


def canonical_tags(df):
    """Settle on one spelling per tag across the whole sheet.

    "Open Science", "Open science" and "OPEN SCIENCE" read as three labels on
    the cards. A winner is picked from the spellings in use rather than Title
    Case imposed, so "OSF", "COVID-19" and "RMarkdown" survive; ranked by
    shouted last, most common, closest to title case, then alphabetically for
    a reproducible rebuild. Terms submitted one way only are left alone.
    """
    spellings = {}
    for tags in df['tags'].values:
        for tag in tags:
            spellings.setdefault(tag.casefold(), Counter())[tag] += 1

    def rank(item):
        spelling, count = item
        return (is_shouted(spelling), -count, -title_case_score(spelling), spelling)

    canonical = {key: min(counter.items(), key=rank)[0]
                 for key, counter in spellings.items()}

    df['tags'] = [[canonical[tag.casefold()] for tag in tags] for tags in df['tags'].values]


def split_cells(df):
    df['creators'] = [[y.strip() for y in x.split(',')] for x in df['creators'].values]
    df['primary_user'] = [[y.strip() for y in x.split(',')] for x in df['primary_user'].values]
    df['material_type'] = [[y.strip() for y in x.split(',')] for x in df['material_type'].values]
    df['education_level'] = [[y.strip() for y in x.split(',')] for x in df['education_level'].values]
    df['subject_areas'] = [[y.strip() for y in x.split(',')] for x in df['subject_areas'].values]
    df['FORRT_clusters'] = [[y.strip() for y in x.split(',')] for x in df['FORRT_clusters'].values]
    # Tags are free text rather than a controlled vocabulary, so unlike the
    # columns above they need separator, placeholder and duplicate handling. A
    # resource with no usable tags is kept, just untagged.
    df['tags'] = [split_tags(x) for x in df['tags'].values]
    df['language'] = [[y.strip() for y in x.split(',')] for x in df['language'].values]


def convert_row_to_file(df, fpath):
    """
    Expects a pandas DataFrame with a 'title' column to name the file.
    If there are duplicates, an index is appended to the filename.
    """
    
    # Read the previous run's files before deleting them, so each resource can
    # keep its `lastmod` for as long as its content is unchanged.
    previous = load_previous(previous_directory(fpath))

    # Replace the generated collection rather than leaving files for rows that
    # have been removed from the source sheet.
    for path in fpath.iterdir():
        if path.is_file() and path.name != '_index.md':
            path.unlink()

    # Track filenames to handle duplicates
    filename_counts = {}

    for index, row in df.iterrows():
        filename = re.sub('[\W_]+', '-', row["title"].lower())
        filename = re.sub('^-', '', filename)
        filename = re.sub('-$', '', filename[:40])

        # Check if filename exists, if so, add a counter
        if filename in filename_counts:
            filename_counts[filename] += 1
            filename_md = fpath / f"{filename}_{filename_counts[filename]}.md"
        else:
            filename_counts[filename] = 1
            filename_md = fpath / f"{filename}.md"

        entry = row.to_dict()
        entry["lastmod"] = resolve_lastmod(
            entry,
            previous.get(filename_md.name),
            lambda: submission_date(entry.get("timestamp")),
        )
        filename_md.write_text(json.dumps(entry, indent=4))


# Import data and prettify it:
def main():
    URL_FORRT = "https://docs.google.com/spreadsheets/d/e/2PACX-1vRgYcUP3ybhe4x05Xp4-GTf-Cn2snBCW8WOP_N7X-9r80AeCpFAGTfWn6ITtBk-haBkDqXAYXh9a_x4/pub?gid=1924034107&single=true&output=csv"

    FORRT = import_data(URL_FORRT)

    f_path = Path.cwd() / 'content' / 'curated_resources'

    # Two independent filters, so Approved never overrides Exclude.
    FORRT = drop_excluded(FORRT)
    try:
        FORRT = hold_unapproved(FORRT)
    except ApprovalCheckError as error:
        keep_previous_files(f_path)
        sys.exit(f'Curated resources not regenerated: {error}. '
                 'The existing files were kept.')

    wrangle_data(FORRT)

    decode_entities(FORRT)

    # Convert single string into list of values

    split_cells(FORRT)

    # After splitting, so every tag in the sheet is compared in its final form.
    canonical_tags(FORRT)

    # Create files

    convert_row_to_file(FORRT, fpath = f_path)

if __name__ == "__main__":
  main()

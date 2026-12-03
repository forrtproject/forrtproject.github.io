"""Bulgarian glossary language metadata, headings and links.

Bulgarian glossary pages have Bulgarian DefinedTerm metadata, mark the English
part of the heading lang="en", and link only to existing internal glossary
routes. This checks the rendered release, including minified or unquoted HTML
attributes.
"""

import json
import re
from urllib.parse import unquote, urlparse


def _bare_english(text):
    """An English term name without brackets, Markdown emphasis or spacing, e.g. "[*p*-value]" -> "p-value"."""
    return re.sub(r"[\[\]*\s]", "", text).casefold()


def check(site):
    pages = site.pages
    known_routes = {"/" + p.path.removesuffix("index.html") for p in pages}
    failures = []
    for p in pages:
        if not p.path.startswith("glossary/bulgarian/") or not p.indexable:
            continue
        found_term = False
        for block in p.jsonld:
            try:
                term = json.loads(block)
            except ValueError:
                continue  # A term route must still have a valid block below.
            if not isinstance(term, dict) or term.get("@type") != "DefinedTerm":
                continue
            found_term = True
            if term.get("inLanguage") != "bg":
                failures.append(f"{p.path} (DefinedTerm language is not bg)")
            term_set = term.get("inDefinedTermSet")
            if not isinstance(term_set, dict):
                failures.append(f"{p.path} (inDefinedTermSet is not an object)")
            elif term_set.get("inLanguage") != "bg":
                failures.append(f"{p.path} (DefinedTermSet language is not bg)")
            # The English name: the bracketed end of the term's name, which Doors shows as a second line
            # without brackets, or of the heading where it keeps them (main).
            name = term.get("name") if isinstance(term.get("name"), str) else ""
            titles = [name] if name.endswith("]") and " [" in name else p.h1_texts
            english = {_bare_english(text) for text in p.h1_english_texts}
            for title in titles:
                if " [" in title and title.endswith("]"):
                    if _bare_english(title.rsplit(" [", 1)[1]) not in english:
                        failures.append(f"{p.path} (English heading suffix lacks lang=en)")
        if not found_term and p.path != "glossary/bulgarian/index.html":
            failures.append(f"{p.path} (missing valid DefinedTerm block)")
        for href in p.anchors:
            url = urlparse(href)
            if url.hostname not in (None, "forrt.org", "staging.forrt.org"):
                continue
            path = unquote(url.path)
            if not path.startswith("/glossary/"):
                continue
            route = path.removesuffix("index.html").rstrip("/") + "/"
            if route not in known_routes:
                failures.append(f"{p.path} (missing glossary link: {href})")
    return failures

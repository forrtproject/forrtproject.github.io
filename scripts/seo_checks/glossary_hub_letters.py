"""Each glossary hub lists every letter once.

Terms in quotation marks file under their first letter. Bulgarian titles in
quotation marks once sorted ahead of A and opened a second О, С and Ш.
"""

import os
import re
from html import unescape

GLOSSARY_LETTERS = re.compile(r"""<nav class=["']?glossary-letters["']?[^>]*>(.*?)</nav>""", re.S)


def glossary_letter_failures(path, hub_html):
    """Letters a glossary hub lists more than once, or [] when it lists none (not a hub)."""
    match = GLOSSARY_LETTERS.search(hub_html)
    if not match:
        return []
    letters = [unescape(re.sub(r"<[^>]+>", "", text)).strip()
               for text in re.findall(r"<a\b[^>]*>(.*?)</a>", match.group(1), re.S)]
    repeated = sorted({letter for letter in letters if letters.count(letter) > 1})
    return [f"{path} (letter {letter} listed more than once)" for letter in repeated]


def check(site):
    failures = []
    glossary = os.path.join(site.public_dir, "glossary")
    hubs = 0
    for language in sorted(os.listdir(glossary)) if os.path.isdir(glossary) else []:
        path = os.path.join(glossary, language, "index.html")
        if language == "references" or not os.path.isfile(path):
            continue
        with open(path, encoding="utf-8") as handle:
            html_text = handle.read()
        hubs += bool(GLOSSARY_LETTERS.search(html_text))
        failures += glossary_letter_failures(f"glossary/{language}/index.html", html_text)
    return failures if hubs else ["glossary/*/index.html (no glossary hub with letters found)"]

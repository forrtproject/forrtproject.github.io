"""Related cards match the picture treatment in their section list (#1255).

The news and Educators' Corner lists use the same picture treatment as the
related cards below their articles, where both use card_picture.
"""


def check(site):
    pages = site.pages
    by_path = {page.path: page for page in pages}
    failures = []
    # Pedagogies uses list_item for its index, which fits every thumbnail into its row.
    for section in ("post", "educators-corner"):
        index = by_path.get(f"{section}/index.html")
        if index is None:
            continue
        # Each article's image derivatives share its bundle folder and have different hashed filenames.
        index_pictures = dict(index.card_pictures)
        failures.extend(
            page.path for page in pages
            if page is not index and page.path.startswith(f"{section}/")
            and any(folder in index_pictures and whole != index_pictures[folder]
                    for folder, whole in page.card_pictures)
        )
    return failures

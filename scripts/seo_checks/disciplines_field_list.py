"""The disciplines page lists its fields once, as the bricks at the top.

The bricks lead to each field's panel, which lists its disciplines. A side list
(`#clusters-sidebar`) or the phone button that opens it (`#clusters-mobile-toggle`)
would name the same seven fields again (#1196).
"""

PAGE = "disciplines/index.html"
REPEATS = ("clusters-sidebar", "clusters-mobile-toggle")


def check(site):
    page = next((p for p in site.pages if p.path == PAGE), None)
    if page is None:
        return []
    return [f"{PAGE} (#{i} repeats the field bricks)" for i in REPEATS if i in page.ids]

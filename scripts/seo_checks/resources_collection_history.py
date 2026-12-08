"""The resources directory's history closes the list, not "Missing a resource?" (#1196).

"How the collection grew" sat under the heading "Missing a resource?", as if it
belonged to the call for suggestions. It now follows the list it describes, so
it comes before that heading.
"""

import os


def check(site):
    path = os.path.join(site.public_dir, "resources", "index.html")
    if not os.path.exists(path):
        return []  # Small fixtures have no directory.
    with open(path, encoding="utf-8", errors="replace") as handle:
        html = handle.read()
    history, heading = html.find('class="collection-about collection-history"'), html.find('id="collection-h"')
    if history < 0 or (heading >= 0 and history > heading):
        return ["resources/index.html"]
    return []

"""The games portal's description closes the list, not "Add a game" (#1196).

"About the portal" and "What each field means" sat under the heading "Add a
game or tell us about one", as if they belonged to the call to add a game. They
now follow the list they describe, so they come before that heading.
"""

import os


def check(site):
    path = os.path.join(site.public_dir, "open-research-games-portal", "index.html")
    if not os.path.exists(path):
        return []  # Small fixtures have no portal.
    with open(path, encoding="utf-8", errors="replace") as handle:
        html = handle.read()
    about, heading = html.find('<div class="games-about">'), html.find('id="games-add"')
    summaries = ("<summary>About the portal</summary>", "<summary>What each field means</summary>")
    if about < 0 or heading < 0 or about > heading or any(s not in html[about:heading] for s in summaries):
        return ["open-research-games-portal/index.html"]
    return []

"""Google Forms in assets/gforms are native, not embedded.

No page embeds a Google Form that assets/gforms/ defines as the site's own form.
"""

import os


def native_google_form_ids():
    folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "gforms")
    return [name[:-len(".json")] for name in sorted(os.listdir(folder)) if name.endswith(".json")]


def embedded_form_failures(public_dir, form_ids):
    problems = []
    for folder, _, files in os.walk(public_dir):
        for name in files:
            if not name.endswith(".html"):
                continue
            path = os.path.join(folder, name)
            with open(path, encoding="utf-8", errors="replace") as handle:
                text = handle.read()
            for form_id in form_ids:
                if 'src="https://docs.google.com/forms/d/e/%s/' % form_id in text:
                    problems.append("%s embeds %s" % (os.path.relpath(path, public_dir), form_id))
    return problems


def check(site):
    return embedded_form_failures(site.public_dir, native_google_form_ids())

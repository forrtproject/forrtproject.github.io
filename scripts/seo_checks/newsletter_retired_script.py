"""No page loads the retired js/newsletter.js (#1170)."""


def check(site):
    return [p.path for p in site.pages if p.loads("js/newsletter.js")]

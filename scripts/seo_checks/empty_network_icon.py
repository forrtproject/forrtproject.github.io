"""No page renders an empty <ul class="network-icon">."""


def check(site):
    return [p.path for p in site.pages if p.empty_network_icons]

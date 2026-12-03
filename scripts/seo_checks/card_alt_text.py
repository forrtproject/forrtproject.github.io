"""List cards use image.alt_text (#1203).

Tested on the card image of a post that sets `image.alt_text`.
"""

ALT_TEXT_CARD_IMAGE = "/educators-corner/025-active-learning-open-research-phd/featured"
ALT_TEXT_CARD_START = "Bronfenbrenner"


def check(site):
    return [p.path for p in site.pages for img in p.imgs
            if ALT_TEXT_CARD_IMAGE in (img.get("src") or "")
            and not (img.get("alt") or "").startswith(ALT_TEXT_CARD_START)]

import re


def slugify(text):
    """Used for every URL segment built from a title or a name."""
    lowered = text.strip().lower()
    return re.sub(r"[^a-z0-9]+", "-", lowered).strip("-")

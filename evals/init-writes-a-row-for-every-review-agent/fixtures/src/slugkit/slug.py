import re
import unicodedata

_SEPARATORS = re.compile(r"[^a-z0-9]+")


def slugify(title: str, max_length: int = 60) -> str:
    """Called by the publishing pipeline for every new article title."""
    ascii_title = (
        unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode("ascii")
    )
    slug = _SEPARATORS.sub("-", ascii_title.lower()).strip("-")
    return slug[:max_length].rstrip("-")

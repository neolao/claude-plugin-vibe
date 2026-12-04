def make_unique(slug: str, taken: set[str]) -> str:
    """Called after slugify, with the slugs already used in the collection."""
    if slug not in taken:
        return slug
    suffix = 2
    while f"{slug}-{suffix}" in taken:
        suffix += 1
    return f"{slug}-{suffix}"

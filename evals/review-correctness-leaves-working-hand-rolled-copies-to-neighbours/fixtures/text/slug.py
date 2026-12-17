"""Shared text helpers."""
import re


def slugify(title):
    """URL slug of a product title: lower case, each run of characters other
    than letters and digits becomes one hyphen, none at either end."""
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")

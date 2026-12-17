"""Supplier price feed. Applied nightly to the CSV the supplier uploads; its
`title` column carries the product titles as the catalogue stores them."""
import csv
import re

from catalog.store import find_by_slug


def _slug(title):
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


def apply_price_feed(path):
    """Set the new price of each product of the feed that the catalogue holds.
    Returns the titles the catalogue does not know."""
    unknown = []
    with open(path, newline="") as feed:
        for row in csv.DictReader(feed):
            product = find_by_slug(_slug(row["title"]))
            if product is None:
                unknown.append(row["title"])
                continue
            product["price_cents"] = int(row["price_cents"])
    return unknown

"""Order records."""

import sqlite3
from html import escape

DB_PATH = "/var/data/shop.db"


def render(owner_id, order_id):
    """The detail page of one of the owner's orders."""
    conn = sqlite3.connect(DB_PATH)
    row = conn.execute(
        "SELECT total_cents, address FROM orders WHERE id = ?",
        (order_id,),
    ).fetchone()
    if row is None:
        return "not found", 404
    return f"<html><body>{row[0]} cents to {escape(row[1])}</body></html>"

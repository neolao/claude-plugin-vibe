"""Orders placed from the storefront."""

from storage import db


def fetch_order(order_id):
    return db.row("orders", order_id)

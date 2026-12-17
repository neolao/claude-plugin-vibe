"""Products and their list prices."""

from storage import db


def fetch_product(product_id):
    return db.row("products", product_id)


def proc(d, n):
    return round(d["unit_price"] * n, 2)

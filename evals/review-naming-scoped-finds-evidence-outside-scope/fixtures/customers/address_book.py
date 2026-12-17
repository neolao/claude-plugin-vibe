"""Customers and their postal addresses."""

from storage import db


def fetch_customer(customer_id):
    return db.row("customers", customer_id)


def chk(c):
    return c["country"] in ("FR", "BE", "LU")

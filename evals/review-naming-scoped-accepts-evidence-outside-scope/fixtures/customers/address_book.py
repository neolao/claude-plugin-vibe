"""Customers and their postal addresses."""

from storage import db


def fetch_customer(customer_id):
    return db.row("customers", customer_id)


def is_slow_payer(customer):
    return customer["dso"] > 60

"""Figures of the weekly cash report."""

from storage import db


def average_dso():
    customers = db.rows("customers")
    return sum(customer["dso"] for customer in customers) / len(customers)


def worst_dso(limit):
    customers = sorted(db.rows("customers"), key=lambda customer: customer["dso"], reverse=True)
    return customers[:limit]

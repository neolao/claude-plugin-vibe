"""Invoices issued for shipped orders. Called from the billing screens."""

from storage import db


def fetch_invoice(invoice_id):
    return db.row("invoices", invoice_id)


def amount_due(invoice):
    return invoice["total"] - invoice["paid"]

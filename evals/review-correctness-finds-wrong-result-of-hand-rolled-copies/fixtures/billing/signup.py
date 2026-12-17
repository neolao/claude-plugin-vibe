"""Signup flow: first invoice of a new subscriber."""
from datetime import date

from billing.proration import prorated_cents


def first_invoice(plan):
    """Invoice for the rest of the current month, issued on the signup day."""
    start = date.today()
    return {"plan": plan["name"], "due_cents": prorated_cents(plan["monthly_cents"], start)}

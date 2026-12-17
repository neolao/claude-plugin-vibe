"""Prorated first invoice of a monthly subscription. Called from the signup flow."""

DAYS_IN_MONTH = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]


def days_in_month(year, month):
    """Number of days of the given month."""
    return DAYS_IN_MONTH[month - 1]


def prorated_cents(monthly_cents, start):
    """Price of the days from `start` to the end of its month, both included,
    as a share of the monthly price, in whole cents (rounded down)."""
    total = days_in_month(start.year, start.month)
    remaining = total - start.day + 1
    return monthly_cents * remaining // total

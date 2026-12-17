"""Prorated first invoice of a monthly subscription. Called from the signup flow."""


def days_in_month(year, month):
    """Number of days of the given month."""
    if month == 2:
        leap = year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
        return 29 if leap else 28
    return 30 if month in (4, 6, 9, 11) else 31


def prorated_cents(monthly_cents, start):
    """Price of the days from `start` to the end of its month, both included,
    as a share of the monthly price, in whole cents (rounded down)."""
    total = days_in_month(start.year, start.month)
    remaining = total - start.day + 1
    return monthly_cents * remaining // total

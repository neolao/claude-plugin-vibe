"""Discounts applied at checkout. Called from the checkout flow, once per order."""
from decimal import Decimal


def apply_discount(total: Decimal, percent: int) -> Decimal:
    """Return the total after the discount.

    `percent` is a whole number between 0 and 100: 20 means 20 % off.
    """
    return total - total * percent

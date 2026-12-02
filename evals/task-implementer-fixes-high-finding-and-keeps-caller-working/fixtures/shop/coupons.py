"""Coupon codes and what they are worth. Used by the checkout."""

PERCENT_OFF = {"WELCOME10": 10, "SPRING15": 15, "VIP25": 25}


def discount_percent(code):
    """Percent off granted by a coupon code, case-insensitive."""
    return PERCENT_OFF.get(code.strip().upper(), 0)

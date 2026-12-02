"""Checkout helpers. Called from the cart page when the shopper types a coupon code."""

from shop.coupons import discount_percent


def coupon_message(code):
    """Line shown under the coupon field once the shopper submits a code."""
    percent = discount_percent(code)
    if percent == 0:
        return "Code not recognised"
    return f"{percent}% off your order"


def total_cents(subtotal_cents, code=None):
    """Amount charged for the cart, coupon applied."""
    if not code:
        return subtotal_cents
    percent = discount_percent(code)
    return subtotal_cents - subtotal_cents * percent // 100

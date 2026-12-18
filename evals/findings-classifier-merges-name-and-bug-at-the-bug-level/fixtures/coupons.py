"""Coupon checks. Called by the checkout before a coupon is applied to an order."""


def is_valid(coupon, now):
    return coupon.expires_at < now


def apply_coupon(order, coupon, now):
    if is_valid(coupon, now):
        order.total = round(order.total * (1 - coupon.rate), 2)
    return order.total

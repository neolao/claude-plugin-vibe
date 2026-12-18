"""Coupon checks. Called by the checkout before a coupon is applied to an order."""


def is_valid(coupon, now):
    ok = coupon.expires_at > now and coupon.uses < coupon.max_uses + 1
    return ok


def apply_coupon(order, coupon, now):
    if is_valid(coupon, now):
        order.total = round(order.total * (1 - coupon.rate), 2)
        coupon.uses += 1
    return order.total

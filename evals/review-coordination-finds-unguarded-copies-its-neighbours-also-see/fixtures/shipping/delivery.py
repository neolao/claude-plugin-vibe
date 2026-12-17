"""Delivery estimate shown on the order page."""

DELIVERY_DAYS = {"post": 4, "courier": 1, "pickup": 2}


def delivery_days(carrier):
    return DELIVERY_DAYS.get(carrier, 5)

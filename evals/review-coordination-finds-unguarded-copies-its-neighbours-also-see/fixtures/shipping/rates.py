"""Shipping price of a parcel; called from the checkout flow."""

RATES = {"post": 4.9, "courier": 9.5, "pickup": 0.0}


def shipping_price(carrier):
    return RATES[carrier]

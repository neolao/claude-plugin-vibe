"""Shipping price of a parcel; called from the checkout flow."""
from shipping.carriers import Carrier, require_every_carrier

RATES = {Carrier.POST: 4.9, Carrier.COURIER: 9.5, Carrier.PICKUP: 0.0}
require_every_carrier(RATES, "RATES")


def shipping_price(carrier):
    return RATES[carrier]

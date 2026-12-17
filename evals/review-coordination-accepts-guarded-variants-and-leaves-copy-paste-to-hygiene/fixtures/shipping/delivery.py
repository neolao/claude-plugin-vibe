"""Delivery estimate shown on the order page."""
from shipping.carriers import Carrier, require_every_carrier

DELIVERY_DAYS = {Carrier.POST: 4, Carrier.COURIER: 1, Carrier.PICKUP: 2}
require_every_carrier(DELIVERY_DAYS, "DELIVERY_DAYS")


def delivery_days(carrier):
    return DELIVERY_DAYS[carrier]

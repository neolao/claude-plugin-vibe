SLOW_CARRIER_DAYS = 5
FAST_CARRIER_DAYS = 2
REMOTE_PREFIXES = ("97", "98")


def delivery_estimate(postcode, carrier, ordered_at):
    """Timestamp at which the parcel should arrive, shown on the confirmation page."""
    days = FAST_CARRIER_DAYS if carrier == "express" else SLOW_CARRIER_DAYS
    if postcode.startswith(REMOTE_PREFIXES):
        days += 3
    return ordered_at + days * 86400

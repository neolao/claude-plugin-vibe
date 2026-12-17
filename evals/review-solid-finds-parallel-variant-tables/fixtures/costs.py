COST_CENTS = {
    "email": 0,
    "sms": 7,
    "push": 1,
}


def delivery_cost_cents(channel, count):
    """Called by the monthly usage report."""
    return COST_CENTS[channel] * count

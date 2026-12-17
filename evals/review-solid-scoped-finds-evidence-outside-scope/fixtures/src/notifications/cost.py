def delivery_cost_cents(channel):
    """Called by the billing module when it prices a notification."""
    if channel == "email":
        return 0
    if channel == "sms":
        return 7
    if channel == "push":
        return 1
    raise ValueError(f"unknown channel: {channel}")

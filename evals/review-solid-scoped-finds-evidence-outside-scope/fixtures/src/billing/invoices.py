from src.notifications.cost import delivery_cost_cents


def channel_label(channel):
    """Printed on the invoice line of each notification."""
    if channel == "email":
        return "Email"
    if channel == "sms":
        return "Text message"
    if channel == "push":
        return "Mobile push"
    raise ValueError(f"unknown channel: {channel}")


def invoice_line(channel, count):
    return f"{channel_label(channel)} x{count}: {delivery_cost_cents(channel) * count}"

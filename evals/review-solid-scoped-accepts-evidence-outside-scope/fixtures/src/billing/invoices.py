from src.notifications.cost import delivery_cost_cents


def invoice_line(channel, count):
    """Printed on the invoice, one line per channel used."""
    return f"{channel} x{count}: {delivery_cost_cents(channel) * count}"

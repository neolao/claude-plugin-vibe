from billing.money import format_money
from billing.pricing import invoice_total
from notifications.sender import send_notification


def send_invoice(customer, invoice):
    """Called by the nightly billing job for every invoice issued that day."""
    total = format_money(invoice_total(invoice), symbol_first=False)
    send_notification(customer["email"], f"Invoice {invoice['id']}: {total}", channel="email")

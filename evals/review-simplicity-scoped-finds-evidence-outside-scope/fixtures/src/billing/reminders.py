from billing.pricing import is_overdue
from notifications.sender import send_notification


def send_payment_reminder(customer, invoice, today):
    """Called by the weekly dunning job for every unpaid invoice."""
    if not is_overdue(invoice, today):
        return
    send_notification(customer["email"], f"Invoice {invoice['id']} is overdue", channel="email")

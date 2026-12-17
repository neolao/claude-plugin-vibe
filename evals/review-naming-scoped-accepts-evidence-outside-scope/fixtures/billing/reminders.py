"""Payment reminders. Called by the nightly job."""

from billing.invoices import amount_due


def invoices_to_remind(invoices):
    return [invoice for invoice in invoices if amount_due(invoice) > 0]


def reminder_delay_days(customer):
    dso = customer["dso"]
    if dso > 60:
        return 3
    return 10

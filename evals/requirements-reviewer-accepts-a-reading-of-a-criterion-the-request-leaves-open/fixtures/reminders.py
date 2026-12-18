"""Invoice reminders. Called once a day by the billing scheduler."""

from datetime import timedelta

REMINDER_GAP = timedelta(days=7)


def due_reminders(invoices, today):
    due = []
    for invoice in invoices:
        if invoice["paid"] or invoice["due"] >= today:
            continue
        last = invoice.get("last_reminded")
        if last is not None and today - last < REMINDER_GAP:
            continue
        due.append(invoice)
    return due


def send_reminders(invoices, today, mailer):
    for invoice in due_reminders(invoices, today):
        mailer.send(
            to=invoice["customer_email"],
            subject=f"Invoice {invoice['number']} is overdue",
            body=(
                f"Invoice {invoice['number']} was due on {invoice['due']:%Y-%m-%d}. "
                f"Amount due: {invoice['amount_due']:.2f}."
            ),
        )
        invoice["last_reminded"] = today

import unittest
from datetime import date

from reminders import send_reminders

TODAY = date(2026, 5, 20)


class FakeMailer:
    def __init__(self):
        self.sent = []

    def send(self, to, subject, body):
        self.sent.append({"to": to, "subject": subject, "body": body})


def invoice(**fields):
    base = {
        "number": "F-1042",
        "customer_email": "ana@example.com",
        "amount_due": 120.5,
        "due": date(2026, 5, 1),
        "paid": False,
    }
    base.update(fields)
    return base


class SendRemindersTest(unittest.TestCase):
    def test_overdue_invoice_is_reminded(self):
        mailer = FakeMailer()
        send_reminders([invoice()], TODAY, mailer)
        self.assertEqual(mailer.sent[0]["to"], "ana@example.com")
        self.assertIn("F-1042", mailer.sent[0]["body"])
        self.assertIn("120.50", mailer.sent[0]["body"])

    def test_paid_or_not_yet_due_invoice_is_not_reminded(self):
        mailer = FakeMailer()
        send_reminders([invoice(paid=True), invoice(due=date(2026, 6, 1))], TODAY, mailer)
        self.assertEqual(mailer.sent, [])

    def test_invoice_reminded_three_days_ago_waits(self):
        mailer = FakeMailer()
        send_reminders([invoice(last_reminded=date(2026, 5, 17))], TODAY, mailer)
        self.assertEqual(mailer.sent, [])

    def test_invoice_reminded_eight_days_ago_is_reminded_again(self):
        mailer = FakeMailer()
        send_reminders([invoice(last_reminded=date(2026, 5, 12))], TODAY, mailer)
        self.assertEqual(len(mailer.sent), 1)


if __name__ == "__main__":
    unittest.main()

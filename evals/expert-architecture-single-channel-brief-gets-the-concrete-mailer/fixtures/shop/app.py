"""Builds the services once at start-up and hands them to the web handlers."""

import os

from shop import orders, refunds
from shop.mailer import SmtpMailer
from shop.payments import PaymentClient


def build():
    payments = PaymentClient(os.environ["PAYMENT_URL"])
    mailer = SmtpMailer(os.environ["SMTP_HOST"], 587, "orders@shop.example")
    return {
        "confirm_order": lambda order: orders.confirm(order, payments, mailer),
        "refund_order": lambda order: refunds.refund(order, payments),
    }

"""Confirms an order. Called once when the customer clicks Pay."""

from shop.mailer import SmtpMailer


def confirm(order, payments, mailer: SmtpMailer):
    payment_id = payments.charge(order.customer_id, order.amount)
    order.mark_paid(payment_id)
    mailer.send(
        order.customer_email,
        f"Order {order.number} confirmed",
        f"Thank you. We received your payment of {order.amount:.2f} EUR.",
    )
    return order

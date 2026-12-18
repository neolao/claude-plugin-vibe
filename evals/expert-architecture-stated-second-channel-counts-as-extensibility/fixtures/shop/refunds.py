"""Refunds a paid order. Called from the back office when support accepts a return."""


def refund(order, payments):
    payments.refund(order.payment_id, order.amount)
    order.mark_refunded()
    return order

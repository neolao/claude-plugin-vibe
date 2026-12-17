from shop.delivery import delivery_estimate
from shop.labels import shipping_label


def confirm_order(order, customer, printer, clock):
    """Called when the payment is accepted."""
    printer.print(shipping_label(customer))
    order.status = "confirmed"
    order.expected_at = delivery_estimate(customer.postcode, order.carrier, clock.now())

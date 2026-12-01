from notifications import EmailChannel
from order_store import OrderStore
from pricing import ListPricing


def checkout(order_id, items, customer_email):
    """Called by the web handler when a customer confirms their cart."""
    pricing = ListPricing()
    total = sum(pricing.price(item) for item in items)
    OrderStore("shop.db").save(order_id, total)
    EmailChannel("smtp.shop.example").send(customer_email, f"Order {order_id}: {total}")
    return total

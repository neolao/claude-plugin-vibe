"""Shipping cost of an order. Called from the checkout summary."""
FREE_SHIPPING_FROM = 50
FLAT_RATE = 4.9

def shipping_cost(order):
    if order["items_total_incl_tax"] >= FREE_SHIPPING_FROM:
        return 0
    return FLAT_RATE

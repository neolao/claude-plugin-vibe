"""Credit granted to a customer. Called when an order is placed."""


def credit_limit(customer):
    dso = customer["dso"]
    if dso > 90:
        return 0
    return customer["base_limit"]

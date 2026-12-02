"""Discount codes at checkout. Called on every load of the checkout page."""


def apply_discount(order, code, rates):
    if code in order["applied_codes"]:
        return order["total"]
    rate = rates[code]
    order["applied_codes"].append(code)
    order["total"] = round(order["total"] * (1 - rate), 2)
    return order["total"]


def remove_discount(order, code, rates):
    order["applied_codes"].remove(code)
    order["total"] = round(order["total"] / (1 - rates[code]), 2)
    return order["total"]

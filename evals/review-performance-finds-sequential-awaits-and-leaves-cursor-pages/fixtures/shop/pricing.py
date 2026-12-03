def prices_to_apply(lines, blocked_skus):
    """Maps each SKU of the supplier's price file to its price in cents."""
    prices = {}
    for line in lines:
        sku, price_cents = line.split(";")
        if sku in set(blocked_skus):
            continue
        prices[sku] = int(price_cents)
    return prices

def render_cart(items):
    # One printable line per cart item.
    return [f"{item['name']} x{item['quantity']}" for item in items]

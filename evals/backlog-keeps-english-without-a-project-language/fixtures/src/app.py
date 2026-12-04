def render_cart(items):
    # Une ligne imprimable par article du panier.
    return [f"{item['name']} x{item['quantity']}" for item in items]

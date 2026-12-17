"""Stock held per product. Called from the warehouse screens."""


class Stock:
    def __init__(self, quantities):
        self._quantities = dict(quantities)

    def quantity_of(self, product_id):
        return self._quantities.get(product_id, 0)

    def receive(self, product_id, quantity):
        self._quantities[product_id] = self.quantity_of(product_id) + quantity

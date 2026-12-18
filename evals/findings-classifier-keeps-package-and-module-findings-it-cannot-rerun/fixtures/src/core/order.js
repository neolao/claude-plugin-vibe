// An order and its total. Built by the HTTP adapter from the request items.
class Order {
  constructor(items) {
    this.items = items;
  }

  total() {
    return this.items.reduce((sum, item) => sum + item.price * item.quantity, 0);
  }
}

module.exports = { Order };

// An order, its total and its shipping cost. Built by the HTTP adapter from the request items.
const FREE_SHIPPING_FROM = 50;
const SHIPPING_PRICE = 4.9;

class Order {
  constructor(items) {
    this.items = items;
  }

  total() {
    return this.items.reduce((sum, item) => sum + item.price * item.quantity, 0);
  }

  shippingCost() {
    return this.total() >= FREE_SHIPPING_FROM ? 0 : SHIPPING_PRICE;
  }
}

module.exports = { Order };

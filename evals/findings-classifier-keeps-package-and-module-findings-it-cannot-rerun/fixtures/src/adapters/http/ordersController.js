// HTTP adapter for orders. Called by src/server.js on every request.
const { Order } = require('../../core/order');

function postOrder(req, res, orders) {
  const order = new Order(req.body.items);
  const total = order.total();
  const shipping = total >= 50 ? 0 : 4.9;
  orders.save(order);
  res.writeHead(201, { 'Content-Type': 'application/json' });
  res.end(JSON.stringify({ total, shipping }));
}

module.exports = { postOrder };

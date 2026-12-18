// Entry point. Started by `npm start`.
const http = require('http');
const { parseBody } = require('tiny-body-parser');
const { postOrder } = require('./adapters/http/ordersController');
const orders = require('./adapters/store/memoryOrders');

http
  .createServer(async (req, res) => {
    req.body = await parseBody(req);
    postOrder(req, res, orders);
  })
  .listen(3000);

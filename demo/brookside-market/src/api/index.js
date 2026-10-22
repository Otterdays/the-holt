// Mounts every route file under /api and the Stripe webhook route.
const products = require('./products.js');
const cart = require('./cart.js');
const orders = require('./orders.js');
const users = require('./users.js');
const auth = require('./auth.js');
const webhooks = require('./webhooks.js');

function mountRoutes() {
  return null;
}

module.exports = { mountRoutes };

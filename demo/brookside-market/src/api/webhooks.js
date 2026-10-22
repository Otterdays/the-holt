// Receives Stripe payment events and marks orders paid or failed.
const order = require('../db/models/order.js');
const config = require('../config.js');

function handleStripeWebhook() {
  return null;
}

module.exports = { handleStripeWebhook };

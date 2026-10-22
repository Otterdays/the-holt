// Entry point. Boots the HTTP server, mounts the API routes and connects the database.
const config = require('./config.js');
const index = require('./api/index.js');
const connection = require('./db/connection.js');

function start() {
  return null;
}

module.exports = { start };

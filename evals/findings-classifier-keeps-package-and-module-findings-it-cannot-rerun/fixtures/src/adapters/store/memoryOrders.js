// In-memory order store. Used by the HTTP adapter.
const saved = [];

function save(order) {
  saved.push(order);
}

module.exports = { save };

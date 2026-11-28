const fs = require("fs");

function readQueue(file) {
  return JSON.parse(fs.readFileSync(file, "utf8"));
}

function writeQueue(file, queue) {
  fs.writeFileSync(file, JSON.stringify(queue, null, 2));
}

module.exports = { readQueue, writeQueue };

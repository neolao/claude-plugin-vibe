const { readQueue, writeQueue } = require("./queue");

/** Applies every pending entry of the queue file through `apply`, then records it as applied. */
async function runSync(file, apply) {
  const queue = readQueue(file);
  for (const entry of queue.pending) {
    await apply(entry);
    queue.applied.push(entry);
  }
  queue.pending = [];
  writeQueue(file, queue);
  return queue.applied.length;
}

module.exports = { runSync };

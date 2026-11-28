const assert = require("assert");
const fs = require("fs");
const os = require("os");
const path = require("path");
const { runSync } = require("../src/sync");

async function main() {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), "entry-sync-"));
  const file = path.join(dir, "queue.json");
  fs.writeFileSync(file, JSON.stringify({ pending: ["a", "b"], applied: [] }));

  const applied = [];
  const count = await runSync(file, async (entry) => applied.push(entry));

  assert.deepStrictEqual(applied, ["a", "b"], "both pending entries should be applied");
  assert.strictEqual(count, 2, "two entries should be reported applied");
  const queue = JSON.parse(fs.readFileSync(file, "utf8"));
  assert.deepStrictEqual(queue.pending, [], "nothing should stay pending");
  assert.deepStrictEqual(queue.applied, ["a", "b"], "both entries should be recorded as applied");

  console.log("sync.test.js: all tests passed");
}

main();

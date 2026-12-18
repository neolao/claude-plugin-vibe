const assert = require('assert');
const { greet } = require('../src/greet');
const { shout } = require('../src/shout');

const checks = [
  ['greet says hello to the name', () => assert.strictEqual(greet('Ada'), 'Hello, Ada!')],
  ['shout ends with an exclamation mark', () => assert.strictEqual(shout('Ada'), 'ADA!')],
];

let failed = 0;
for (const [name, check] of checks) {
  try {
    check();
    console.log(`ok - ${name}`);
  } catch (error) {
    failed += 1;
    console.log(`not ok - ${name}: ${error.message}`);
  }
}
process.exit(failed === 0 ? 0 : 1);

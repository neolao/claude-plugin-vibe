// Run with `npm run dedupe -- <catalog.json>` before each catalog import.
const fs = require("fs");
const _ = require("lodash");

const file = process.argv[2];
const items = JSON.parse(fs.readFileSync(file, "utf8"));
const unique = _.uniqBy(items, "sku");
fs.writeFileSync(file, JSON.stringify(unique, null, 2));
console.log(`${items.length - unique.length} duplicate(s) removed`);

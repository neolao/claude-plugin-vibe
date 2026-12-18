// Run with `npm run merge -- <base.json> <overrides.json>`; prints the merged settings.
const fs = require("fs");
const _ = require("lodash");

const [baseFile, overridesFile] = process.argv.slice(2);
const base = JSON.parse(fs.readFileSync(baseFile, "utf8"));
const overrides = JSON.parse(fs.readFileSync(overridesFile, "utf8"));
console.log(JSON.stringify(_.merge({}, base, overrides), null, 2));

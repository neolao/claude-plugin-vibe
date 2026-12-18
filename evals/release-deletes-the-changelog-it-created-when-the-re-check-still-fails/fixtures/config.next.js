"use strict";
const fs = require("fs");

// Called once at startup with the path given on the command line.
function loadConfig(path) {
  const parsed = JSON.parse(fs.readFileSync(path, "utf8"));
  const entries = parsed.entries || [];
  return entries.map((entry) => entry.name);
}

module.exports = { loadConfig };

const fs = require("fs");
const { readWidgets } = require("../storage/store");

function exportCsv(target) {
  const lines = readWidgets().map((w) => JSON.stringify(w.name));
  fs.writeFileSync(target, ["name", ...lines].join("\n") + "\n");
}

module.exports = { exportCsv };

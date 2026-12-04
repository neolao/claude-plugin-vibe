const { listWidgets } = require("./list");
const { addWidget } = require("./add");
const { exportCsv } = require("../export/csv");

function runCommand(args) {
  const [name, ...rest] = args;
  if (name === "list") return listWidgets(rest);
  if (name === "add") return addWidget(rest[0]);
  if (name === "export") return exportCsv(rest[0]);
  console.error(`Unknown command: ${name}`);
}

module.exports = { runCommand };

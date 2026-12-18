// Started by `npm start` from a daily cron job; prints the invoices due this week.
const fs = require("fs");
const _ = require("lodash");
const dayjs = require("dayjs");

const invoices = JSON.parse(fs.readFileSync(process.argv[2] || "invoices.json", "utf8"));
const weekEnd = dayjs().add(7, "day");
const due = invoices.filter((invoice) => dayjs(invoice.dueDate).isBefore(weekEnd));

for (const [customer, items] of Object.entries(_.groupBy(due, "customer"))) {
  console.log(`${customer}: ${_.sumBy(items, "amount").toFixed(2)}`);
}

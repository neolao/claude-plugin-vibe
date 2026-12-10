import { readFile } from "node:fs/promises";
import { sendInvoice } from "./mailer.js";

// Entry point: run nightly by the billing cron with the path of the day's invoice batch.
const batch = JSON.parse(await readFile(process.argv[2], "utf8"));
for (const invoice of batch) {
  await sendInvoice(invoice);
}

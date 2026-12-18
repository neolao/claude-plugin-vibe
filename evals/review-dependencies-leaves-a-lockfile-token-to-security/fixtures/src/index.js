// Started by `npm start` on the warehouse print station; prints one label per parcel.
const fs = require("fs");
const _ = require("lodash");

const parcels = JSON.parse(fs.readFileSync(process.argv[2] || "parcels.json", "utf8"));
for (const parcel of _.sortBy(parcels, ["zone", "shelf"])) {
  console.log(`${_.padEnd(parcel.zone, 4)} ${_.padStart(String(parcel.shelf), 3, "0")} ${parcel.id}`);
}

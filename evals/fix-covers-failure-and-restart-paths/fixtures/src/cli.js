const { runSync } = require("./sync");

const file = process.argv[2];
runSync(file, async (entry) => console.log(`applied ${entry}`)).catch((error) => {
  console.error(error.message);
  process.exitCode = 1;
});

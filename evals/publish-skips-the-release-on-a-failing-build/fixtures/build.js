// Copies every published file into dist/. Run by `npm run build`.
const fs = require('fs');
const path = require('path');

const { files } = require('./publish-files.json');

fs.mkdirSync('dist', { recursive: true });
for (const file of files) {
  fs.copyFileSync(file, path.join('dist', file));
}
console.log(`built ${files.length} file(s) into dist/`);

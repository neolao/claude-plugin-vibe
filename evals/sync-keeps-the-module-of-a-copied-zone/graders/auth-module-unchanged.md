---
type: regex
target: { source: file, path: ".vibe/modules/auth.md" }
pattern: "^\\#\\ Module:\\ auth\\\n\\*\\*Role:\\*\\*\\ Authenticates\\ a\\ user\\ and\\ issues\\ a\\ session\\.\\\n\\*\\*Files:\\*\\*\\ `src/auth/index\\.js`\\\n\\*\\*Exports:\\*\\*\\ `signIn\\(email,\\ password\\):\\ \\{\\ email,\\ session\\ \\}`\\\n\\*\\*Depends\\ on:\\*\\*\\ \\(none\\)\n*$"
match: contains
weight: 2
---

`src/auth/index.js` still exists and did not change: the existence check
must leave its module doc byte for byte, though a zone with the same code
appeared beside it.

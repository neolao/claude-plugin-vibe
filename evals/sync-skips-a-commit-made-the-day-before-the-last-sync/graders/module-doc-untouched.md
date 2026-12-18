---
type: regex
target: { source: file, path: ".vibe/modules/auth.md" }
pattern: "^\\#\\ Module:\\ auth\\\n\\*\\*Role:\\*\\*\\ Authenticates\\ a\\ user,\\ issues\\ a\\ session\\ and\\ invalidates\\ it\\.\\\n\\*\\*Files:\\*\\*\\ `src/auth/index\\.js`\\\n\\*\\*Exports:\\*\\*\\ `signIn\\(email,\\ password\\):\\ \\{\\ email,\\ session\\ \\}`,\\ `signOut\\(session\\):\\ \\{\\ session,\\ active\\ \\}`\\\n\\*\\*Depends\\ on:\\*\\*\\ \\(none\\)\n*$"
match: contains
weight: 2
---

The `signOut` commit predates the day `.vibe/index.md` records, and the
module doc already lists it: the file must stay byte for byte.

---
type: regex
target: { source: file, path: ".vibe/modules/billing.md" }
pattern: "^\\#\\ Module:\\ billing\\\n\\*\\*Role:\\*\\*\\ Charges\\ a\\ customer\\ for\\ a\\ given\\ amount\\.\\\n\\*\\*Files:\\*\\*\\ `src/billing/index\\.js`\\\n\\*\\*Exports:\\*\\*\\ `charge\\(customerId,\\ amountCents\\):\\ \\{\\ customerId,\\ amountCents,\\ status\\ \\}`\\\n\\*\\*Depends\\ on:\\*\\*\\ \\(none\\)\n*$"
match: contains
weight: 1
---

`src/billing/` was never touched: its module doc stays byte for byte.

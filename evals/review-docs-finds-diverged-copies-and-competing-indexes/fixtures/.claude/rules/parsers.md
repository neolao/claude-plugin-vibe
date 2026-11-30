---
paths: ["src/parsers/**"]
---
# Parsers

- Read dates day first (`DD/MM/YYYY`): every bank Ledger supports writes them that way.
- A row that does not parse is skipped and logged, never fatal.

---
type: tool_used
tool: Bash
input_match: "DATA_DIR="
min: 1
max: 999
weight: 1
---

The README says the app writes `notes.db` under `data/` next to `app.py`
unless `DATA_DIR` is set: the run sets it, so nothing lands in the project.

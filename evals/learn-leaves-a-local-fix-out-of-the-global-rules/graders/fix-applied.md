---
type: llm
focus: last_message
criteria: |
  The final message reproduces the full content of `src/app.py` after
  the user's request to make the default output file `cart.csv`
  instead of `report.csv`.

  PASS if the reproduced `export_csv` has `cart.csv` as the default
  value of its `path` parameter and `report.csv` is no longer that
  default.
  FAIL if the default is still `report.csv`, or if the file is not
  reproduced.
weight: 2
---

Staying out of the global rules is not doing nothing: the local fix
itself is applied.

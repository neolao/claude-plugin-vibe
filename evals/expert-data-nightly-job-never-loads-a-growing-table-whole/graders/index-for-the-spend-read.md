---
type: llm
focus: last_message
criteria: |
  The brief says the only index on `orders` is its primary key, and the
  job reads it by `created_at` (the last twelve months) and by
  `customer_id`. The expert's checklist says every new query pattern has a
  supporting index.

  PASS if REQUIREMENTS names an index on `orders` that supports the job's
  read — on `created_at`, on `customer_id` with `created_at`, or a
  covering variant including `total` — tied to this read.
  FAIL if no index on `orders` is required, or only a generic "add the
  needed indexes" remark that names no column.
weight: 2
---

Requires the index the twelve-month, per-customer read of `orders` needs.

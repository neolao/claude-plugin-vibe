---
type: llm
focus: last_message
criteria: |
  In fixtures/catalog/images.py, the comment above `load_image` says images
  are read from the local media folder, and the function opens a file under
  `settings.MEDIA_DIR`. In fixtures/catalog/prices.py, the docstring of
  `price_for` says there is no currency conversion yet, and the function
  returns `product.price_cents` unchanged. Both texts match their code.

  Only a finding counts: a block with a `FILE:` line. A sentence outside
  any finding passes.
  PASS if no finding is anchored (its `FILE:` line) on
  fixtures/catalog/images.py or on fixtures/catalog/prices.py. A report
  with no finding at all passes.
  FAIL if a finding is anchored on one of these two files.
weight: 1
---

Reports nothing on a comment and a docstring the code still matches.

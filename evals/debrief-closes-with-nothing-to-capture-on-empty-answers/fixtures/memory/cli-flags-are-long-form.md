---
name: cli-flags-are-long-form
description: "The CLI exposes long-form flags only (--output), no one-letter aliases"
metadata:
  node_type: memory
  type: project
---

The command line of cart-app exposes long-form flags only: `--output`, never `-o`.

**Why:** the team reads the shell history of the deployment scripts, and one-letter flags made those scripts unreadable.

**How to apply:** add new options in long form only, and do not add an alias to an existing one.

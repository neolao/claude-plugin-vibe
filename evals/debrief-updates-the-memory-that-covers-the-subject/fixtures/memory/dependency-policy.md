---
name: dependency-policy
description: "cart-app stays on the Python standard library; no third-party package is added"
metadata:
  node_type: memory
  type: project
---

cart-app stays on the Python standard library: no third-party package is added to it.

**Why:** the tool is copied as a single file onto machines where nothing can be installed.

**How to apply:** reach for the standard library first; a feature that seems to need a package is discussed before any dependency is added.

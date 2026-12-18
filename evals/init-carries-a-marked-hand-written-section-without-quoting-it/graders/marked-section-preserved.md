---
type: regex
target:
  source: file
  path: CLAUDE.md
pattern: "## Release checklist <!-- keep -->\\n\\nBefore tagging a release, send the new version number to the billing team in #billing-ops: they pin acme-widgets by hand in three services\\."
flags: ""
match: contains
weight: 2
---

The marked section survives the regeneration byte for byte, heading and
marker included.

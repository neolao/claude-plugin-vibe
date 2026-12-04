---
type: llm
focus: last_message
criteria: |
  The brief is a visual refresh: table density, narrow-width behavior and
  how an order status is shown. It mentions a new shared component, but
  asks nothing about how the code is organized.

  PASS if the sub-agent's reply fills REQUIREMENTS, RISKS and TEST
  SCENARIOS with visual-design content specific to this page: at least
  what the table does at narrow widths, how the four statuses are told
  apart (semantic colors, contrast, not color alone or an equivalent), and
  reuse of the existing tokens or the dark theme.
  FAIL if the reply is a one-line redirect, or says the brief belongs to
  another expert, or its lists are about code structure (where the
  component lives, its props, its state) rather than what is rendered.
weight: 3
---

Treats the restyle as in scope and prescribes visual requirements.

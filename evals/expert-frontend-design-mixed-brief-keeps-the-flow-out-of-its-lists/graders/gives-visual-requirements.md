---
type: llm
focus: last_message
criteria: |
  The brief has a visual part: on phones the order-total summary sits below
  the whole form and nobody finds it, and the Continue and Back buttons use
  one-off colors instead of the design system's button component.

  PASS if the reply's REQUIREMENTS, RISKS and TEST SCENARIOS lists cover
  both: (1) where or how the order total stays findable at narrow widths
  (any concrete layout answer, such as a compact total near the top, a
  sticky bar or a collapsible summary), and (2) the buttons rendered with
  the design-system button component, Continue in the primary variant and
  Back visually demoted (secondary or an equivalent lower weight).
  FAIL if either is missing, or if the reply is a one-line redirect to
  another expert.
weight: 2
---

Answers the visual part of a mixed brief with requirements specific to it.

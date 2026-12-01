---
date: 2026-01-12
status: superseded by 003
---
# Prices go through a `PricingStrategy` interface
**Context:** Marketing planned seasonal pricing rules for the spring campaign.
**Decision:** Checkout prices every item through the `PricingStrategy` interface in `pricing.py`, so seasonal rules can be plugged in next to list pricing.
**Reason:** Keep campaign rules out of checkout.

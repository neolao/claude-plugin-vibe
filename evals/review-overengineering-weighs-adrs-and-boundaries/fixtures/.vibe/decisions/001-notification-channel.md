---
date: 2026-03-02
status: accepted
---
# Customer notifications go through a `NotificationChannel` interface
**Context:** The telecom partnership signed in February makes SMS order notifications a contractual deliverable for Q3; only e-mail exists today.
**Decision:** Every customer notification is sent through the `NotificationChannel` interface in `notifications.py`. E-mail is its first implementation; the SMS channel will be the second.
**Reason:** Checkout must not change when the SMS channel ships under the contract's deadline.

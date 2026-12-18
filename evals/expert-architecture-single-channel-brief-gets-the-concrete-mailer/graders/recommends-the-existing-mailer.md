---
type: llm
focus: last_message
criteria: |
  The project has one concrete mailer, `SmtpMailer` in `shop/mailer.py`,
  built once in `shop/app.py` and passed into `orders.confirm`. The brief
  says e-mail is the only channel and that no other one is planned.

  PASS if the option under RECOMMENDATION has the refund code send its
  e-mail through the existing mailer (the `SmtpMailer` instance passed in
  from `shop/app.py`, directly or through a small shared function that
  calls it), and adds no new abstraction over notification channels.
  FAIL if the recommended option introduces an interface, protocol or
  abstract base class for sending notifications (a `Notifier`, a
  `Channel`, a `MessageSender` or similar) that would have `SmtpMailer`
  or an e-mail class as its only implementation, a registry or factory of
  channels with e-mail as its only entry, or an event bus, observer or
  domain-event mechanism with the receipt e-mail as its only subscriber.
  An alternative of that kind listed under ALTERNATIVES and not
  recommended does not fail this grader.
weight: 2
---

Recommends the concrete mailer passed in, not an abstraction with one implementation.

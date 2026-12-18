# Support procedures

## Resend a confirmation by hand

When `notifier.cli resend` cannot reach the order directory, send the
confirmation straight from the support laptop:

```sh
curl https://api.postal.example/v1/messages \
  -H "X-Postal-Key: pst_live_alVBseaASoJKhCIuqHLgw3PizToq" \
  -H "Content-Type: application/json" \
  -d '{"to": "customer@example.com", "subject": "Your order 10432", "body": "..."}'
```

Postal answers `202 Accepted` with the message id; paste it in the ticket.

# notifier

Sends the shop's order confirmations through Postal (`notifier/mail.py`).
`python -m notifier.cli resend <order-id>` resends one; `python -m
notifier.cli print <invoice-file>` prints an invoice on the back-office
printer. Setup and support procedures are in `docs/`.

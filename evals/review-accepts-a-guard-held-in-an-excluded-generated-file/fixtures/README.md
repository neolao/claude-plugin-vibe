# invoice-desk

Invoicing back office of a small agency. `app/` holds the upload checks
and the customer e-mails, `locales/` the message catalogue the e-mails are
built from, `web/` the upload widget of the invoice page and its settings,
`scripts/` the build helpers (`make generate` runs them before every
build). Tests run with `python3 -m unittest discover tests`.

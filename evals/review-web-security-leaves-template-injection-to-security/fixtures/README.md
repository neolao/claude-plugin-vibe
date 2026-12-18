# greetings

A small Flask service behind the shop's public site: `GET /card?name=…`
returns the greeting card a visitor personalizes, `GET /search?q=…` searches
the card catalogue. Run it with `flask --app greetings.app run`.

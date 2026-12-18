CARDS = [
    {"slug": "birthday", "title": "Happy birthday"},
    {"slug": "thanks", "title": "Thank you"},
    {"slug": "congrats", "title": "Congratulations"},
]


def search(query):
    needle = query.lower()
    return [card for card in CARDS if needle in card["title"].lower()]

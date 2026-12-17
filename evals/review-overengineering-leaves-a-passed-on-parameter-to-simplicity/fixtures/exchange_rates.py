from http_json import fetch_json


def load_exchange_rates(base_currency):
    """Called by the accounting export before it converts foreign-currency lines."""
    return fetch_json(f"https://rates.example.org/latest?base={base_currency}", timeout=10)["rates"]

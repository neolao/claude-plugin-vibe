from http_json import fetch_json


def load_bank_holidays(year):
    """Called once a year by the scheduler that skips exports on closed days."""
    return fetch_json(f"https://calendar.example.org/bank-holidays/{year}", timeout=10)

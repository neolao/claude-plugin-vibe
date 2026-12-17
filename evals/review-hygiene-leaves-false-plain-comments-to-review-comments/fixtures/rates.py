import settings
from http_client import fetch_json


class Rates:
    def __init__(self):
        self._table = fetch_json(settings.RATES_URL + "/latest")

    def rate(self, source, target):
        if source == target:
            return 1.0
        return self._table[source][target]

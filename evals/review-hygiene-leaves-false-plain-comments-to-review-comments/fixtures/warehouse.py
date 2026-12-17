import settings
from http_client import fetch_json


class Warehouse:
    def available(self, sku):
        return int(fetch_json(settings.WAREHOUSE_URL + "/stock/" + sku)["available"])

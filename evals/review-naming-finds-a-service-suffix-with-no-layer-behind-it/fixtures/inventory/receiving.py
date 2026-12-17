"""Books an uploaded delivery note into the stock."""

from inventory.csv_service import CsvService


def book_delivery(stock, path):
    for product_id, quantity in CsvService().read_deliveries(path):
        stock.receive(product_id, quantity)

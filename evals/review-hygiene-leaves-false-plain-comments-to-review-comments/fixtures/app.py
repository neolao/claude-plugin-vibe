import json
import sys

from catalog.images import load_image
from catalog.model import Product
from catalog.prices import price_for
from catalog.stock import stock_for
from rates import Rates
from warehouse import Warehouse


def page(products, rates, warehouse):
    return [
        {
            "name": product.name,
            "price_cents": price_for(product, rates),
            "stock": stock_for(product, warehouse),
            "image_bytes": len(load_image(product)),
        }
        for product in products
    ]


def main():
    products = [Product(**row) for row in json.load(sys.stdin)]
    json.dump(page(products, Rates(), Warehouse()), sys.stdout)


if __name__ == "__main__":
    main()

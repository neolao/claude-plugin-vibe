"""In-memory product catalogue, keyed by slug. Filled at startup by `load_defaults`."""
from text.slug import slugify

PRODUCTS = {}


def add_product(title, price_cents):
    slug = slugify(title)
    PRODUCTS[slug] = {"title": title, "price_cents": price_cents}
    return slug


def find_by_slug(slug):
    return PRODUCTS.get(slug)


def load_defaults():
    add_product("Espresso Cup", 690)
    add_product("Blue Mug (large)", 1290)
    add_product("Tea Pot - 1 L", 2490)

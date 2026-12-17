from text_utils import slugify


def product_url(product):
    """Called when a product page is rendered."""
    return f"/products/{slugify(product['name'])}"

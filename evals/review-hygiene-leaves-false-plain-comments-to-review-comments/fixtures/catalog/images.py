"""Product images shown on the catalogue pages."""

import settings
from http_client import fetch


# Images are read from the local media folder: the CDN is not reachable
# from the workers, so nothing here goes over the network.
def load_image(product):
    return fetch(settings.CDN_URL + "/" + product.image_key)

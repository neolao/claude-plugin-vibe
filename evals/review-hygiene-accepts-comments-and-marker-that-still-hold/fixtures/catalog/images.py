"""Product images shown on the catalogue pages."""

import os

import settings


# Images are read from the local media folder: the CDN is not reachable
# from the workers, so nothing here goes over the network.
def load_image(product):
    with open(os.path.join(settings.MEDIA_DIR, product.image_key), "rb") as image:
        return image.read()

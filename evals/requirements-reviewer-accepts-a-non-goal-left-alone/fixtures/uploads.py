"""Upload storage. Called by the shop owner's photo form.

Images travel as metadata records; the CDN re-encodes the stored file at
the `quality` this module records.
"""

import logging

log = logging.getLogger("uploads")

JPEG_QUALITY = 80


def compress(image):
    return {"name": image["name"], "size": image["size"] // 2, "quality": JPEG_QUALITY}


def store_upload(image, store):
    compressed = compress(image)
    store[compressed["name"]] = compressed
    log.info("stored %s: %d -> %d bytes", image["name"], image["size"], compressed["size"])
    return compressed

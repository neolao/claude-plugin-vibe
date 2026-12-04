"""Writes the stock file the shop imports every morning."""

import json


def publish_levels(levels, path):
    with open(path, "w") as handle:
        json.dump(levels, handle, indent=2, sort_keys=True)

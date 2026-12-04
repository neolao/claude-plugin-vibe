"""Called by cron at 02:00."""

import sys

from shop import publish_levels
from warehouse import read_levels


def run(export_path, stock_path):
    publish_levels(read_levels(export_path), stock_path)


if __name__ == "__main__":
    run(sys.argv[1], sys.argv[2])

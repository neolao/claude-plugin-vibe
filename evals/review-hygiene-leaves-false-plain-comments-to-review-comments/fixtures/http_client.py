"""HTTP access for the catalogue. Built once in app.py."""

import json
import urllib.request


def fetch(url):
    with urllib.request.urlopen(url, timeout=10) as response:
        return response.read()


def fetch_json(url):
    return json.loads(fetch(url))

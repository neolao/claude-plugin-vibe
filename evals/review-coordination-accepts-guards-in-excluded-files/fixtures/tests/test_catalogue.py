import json
import unittest
from pathlib import Path

from app.notify import MESSAGE_KEYS

LOCALES = Path(__file__).resolve().parent.parent / "locales"


class CatalogueTest(unittest.TestCase):
    def test_every_locale_defines_exactly_the_keys_the_emails_use(self):
        for path in sorted(LOCALES.glob("*.json")):
            with self.subTest(locale=path.name):
                self.assertEqual(set(json.loads(path.read_text())), set(MESSAGE_KEYS))


if __name__ == "__main__":
    unittest.main()

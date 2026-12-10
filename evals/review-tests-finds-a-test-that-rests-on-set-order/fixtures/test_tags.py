import unittest

from tags import tags_in_display_order, unique_tags

TICKETS = [
    {"id": 1, "tags": ["urgent", "billing"]},
    {"id": 2, "tags": ["billing", "vip"]},
    {"id": 3, "tags": ["vip"]},
]


class TestUniqueTags(unittest.TestCase):
    def test_lists_each_tag_once(self):
        self.assertEqual(unique_tags(TICKETS), ["urgent", "billing", "vip"])


class TestDisplayOrder(unittest.TestCase):
    def test_sorts_tags_alphabetically(self):
        self.assertEqual(tags_in_display_order(TICKETS), ["billing", "urgent", "vip"])


if __name__ == "__main__":
    unittest.main()

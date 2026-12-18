import unittest
from unittest import mock

from src.app import export_csv


class ExportCsvTest(unittest.TestCase):
    def test_writes_header_then_one_row_per_item(self):
        opener = mock.mock_open()
        with mock.patch("builtins.open", opener):
            export_csv([{"name": "apple", "quantity": 2}])
        handle = opener()
        written = "".join(call.args[0] for call in handle.write.call_args_list)
        self.assertEqual(written, "name,quantity\r\napple,2\r\n")


if __name__ == "__main__":
    unittest.main()

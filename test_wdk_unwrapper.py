import unittest
from unittest.mock import patch, MagicMock
from wdk_unwrapper import WDKUnwrapper

class TestWDKUnwrapper(unittest.TestCase):

    @patch('wdk_unwrapper.WDKClient')
    def test_discover_and_report(self, MockWDKClient):
        # Mock the WDKClient methods
        mock_client = MockWDKClient.return_value
        mock_client.get_record_classes.return_value = ["gene"]
        mock_client.get_questions_for_record_class.return_value = [
            {"urlSegment": "search1"}
        ]
        mock_client.get_search_details.return_value = {
            "parameters": [{"name": "param1", "type": "string"}],
            "attributes": [{"name": "attr1"}],
            "tables": [{"name": "table1"}]
        }

        # Initialize and run the unwrapper
        unwrapper = WDKUnwrapper("https://test.com/api")
        unwrapper.discover()
        report = unwrapper.generate_report()

        # Check the report
        expected_report = """
Record Type: gene
  Search: search1
    Parameters:
      - param1 (string)
    Attributes:
      - attr1
    Tables:
      - table1
--------------------
""".strip()
        self.assertEqual(report.strip(), expected_report)

if __name__ == '__main__':
    unittest.main()

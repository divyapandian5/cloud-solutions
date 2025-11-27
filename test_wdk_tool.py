import unittest
from unittest.mock import patch, MagicMock
from wdk_tool import WDKTool, create_wdk_tool
from wdk_service import WDKService

class TestWDKTool(unittest.TestCase):

    @patch('wdk_tool.WDKService')
    def test_create_wdk_tool(self, MockWDKService):
        # Mock the WDKService
        mock_service = MockWDKService.return_value

        # Create the WDKTool
        base_url = "https://test.com/api"
        tool = create_wdk_tool(base_url)

        # Check that the WDKService was instantiated correctly
        MockWDKService.assert_called_once_with(base_url)

        # Check that the tool has the correct service instance
        self.assertIsInstance(tool, WDKTool)
        self.assertEqual(tool.service, mock_service)

    @patch('wdk_service.WDKService')
    def test_wdk_tool_delegation(self, MockWDKService):
        # Mock the WDKService and its dynamic method
        mock_service = MockWDKService.return_value
        mock_service.some_dynamic_method.return_value = "success"

        # Create the WDKTool
        tool = WDKTool(mock_service)

        # Call the dynamic method on the tool
        result = tool.some_dynamic_method(param="value")

        # Check that the call was delegated to the service
        mock_service.some_dynamic_method.assert_called_once_with(param="value")
        self.assertEqual(result, "success")

if __name__ == '__main__':
    unittest.main()

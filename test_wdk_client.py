import unittest
from unittest.mock import patch, MagicMock
from wdk_client import WDKClient

class TestWDKClient(unittest.TestCase):

    def setUp(self):
        self.base_url = "https://test.com/api"
        self.client = WDKClient(self.base_url)

    @patch('requests.Session.get')
    def test_get_record_classes(self, mock_get):
        mock_response = MagicMock()
        mock_response.json.return_value = ["record1", "record2"]
        mock_get.return_value = mock_response

        result = self.client.get_record_classes()

        mock_get.assert_called_once_with(f"{self.base_url}/record-types")
        self.assertEqual(result, ["record1", "record2"])

    @patch('requests.Session.get')
    def test_get_record_class(self, mock_get):
        mock_response = MagicMock()
        mock_response.json.return_value = {"name": "record1"}
        mock_get.return_value = mock_response

        result = self.client.get_record_class("record1")

        mock_get.assert_called_once_with(f"{self.base_url}/record-types/record1")
        self.assertEqual(result, {"name": "record1"})

    @patch('requests.Session.get')
    def test_get_questions_for_record_class(self, mock_get):
        mock_response = MagicMock()
        mock_response.json.return_value = ["question1", "question2"]
        mock_get.return_value = mock_response

        result = self.client.get_questions_for_record_class("gene")

        mock_get.assert_called_once_with(f"{self.base_url}/record-types/gene/searches")
        self.assertEqual(result, ["question1", "question2"])

    @patch('requests.Session.get')
    def test_get_search_details(self, mock_get):
        mock_response = MagicMock()
        mock_response.json.return_value = {"name": "search1"}
        mock_get.return_value = mock_response

        result = self.client.get_search_details("gene", "search1")

        mock_get.assert_called_once_with(f"{self.base_url}/record-types/gene/searches/search1")
        self.assertEqual(result, {"name": "search1"})

    @patch('requests.Session.get')
    def test_get_questions(self, mock_get):
        mock_response = MagicMock()
        mock_response.json.return_value = ["question1", "question2"]
        mock_get.return_value = mock_response

        result = self.client.get_questions()

        mock_get.assert_called_once_with(f"{self.base_url}/questions")
        self.assertEqual(result, ["question1", "question2"])

    @patch('requests.Session.get')
    def test_get_question(self, mock_get):
        mock_response = MagicMock()
        mock_response.json.return_value = {"name": "question1"}
        mock_get.return_value = mock_response

        result = self.client.get_question("question1")

        mock_get.assert_called_once_with(f"{self.base_url}/questions/question1")
        self.assertEqual(result, {"name": "question1"})

    @patch('requests.Session.post')
    def test_get_answer(self, mock_post):
        mock_response = MagicMock()
        mock_response.json.return_value = {"result": "answer"}
        mock_post.return_value = mock_response

        question_name = "question1"
        parameters = {"param1": "value1"}
        formatting = {"format": "standard"}

        result = self.client.get_answer(question_name, parameters, formatting)

        expected_url = f"{self.base_url}/questions/{question_name}/answer"
        expected_json = {
            "answerSpec": {
                "questionName": question_name,
                "parameters": parameters,
            },
            "formatting": formatting,
        }

        mock_post.assert_called_once_with(expected_url, json=expected_json)
        self.assertEqual(result, {"result": "answer"})

if __name__ == '__main__':
    unittest.main()

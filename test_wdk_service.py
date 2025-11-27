import unittest
from unittest.mock import patch, MagicMock
from wdk_service import WDKService

class TestWDKService(unittest.TestCase):

    @patch('wdk_service.WDKClient')
    def test_dynamic_method_generation(self, MockWDKClient):
        # Mock the WDKClient methods
        mock_client = MockWDKClient.return_value
        mock_client.get_record_classes.return_value = ["gene"]
        mock_client.get_questions_for_record_class.return_value = [
            {
                "name": "GenesByTaxon",
                "displayName": "Genes by Taxon",
                "urlSegment": "GenesByTaxonGene",
                "parameters": [
                    {"name": "organism", "type": "string", "help": "Organism name"}
                ],
                "fullName": "Genes.GenesByTaxon"
            }
        ]
        mock_client.get_answer.return_value = {"result": "success"}

        # Initialize the WDKService
        service = WDKService("https://test.com/api")

        # Check if the dynamic method was created
        self.assertTrue(hasattr(service, "GenesByTaxonGene"))

        # Check the docstring
        expected_docstring = """
        Executes the 'Genes by Taxon' question.

        Args:
            formatting (dict, optional): A dictionary specifying the desired report format.
                                         Defaults to a standard format.
            organism (string): Organism name
        """
        self.assertEqual(service.GenesByTaxonGene.__doc__.strip(), expected_docstring.strip())

        # Execute the dynamic method
        response = service.GenesByTaxonGene(organism="Plasmodium falciparum 3D7")

        # Check if the get_answer method was called with the correct parameters
        mock_client.get_answer.assert_called_once_with(
            "gene",
            "GenesByTaxonGene",
            {"organism": "Plasmodium falciparum 3D7"},
            {"format": "standard", "formatConfig": {"tables": ["default"]}}
        )
        self.assertEqual(response, {"result": "success"})

if __name__ == '__main__':
    unittest.main()

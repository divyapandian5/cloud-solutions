import logging
import requests
from wdk_client import WDKClient

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class WDKService:
    """
    A dynamic client for a WDK service.

    This class inspects the available record classes and questions of a WDK
    service and dynamically creates methods for each question.

    Args:
        base_url (str): The base URL of the WDK service.
    """
    def __init__(self, base_url):
        self.client = WDKClient(base_url)
        self._generate_methods()

    def _generate_methods(self):
        """
        Generates methods for each question in the WDK service.
        """
        try:
            record_classes = self.client.get_record_classes()
            for rc_name in record_classes:
                try:
                    questions = self.client.get_questions_for_record_class(rc_name)
                    for question in questions:
                        method_name = self._sanitize_name(question['urlSegment'])
                        setattr(self, method_name, self._create_method(rc_name, question))
                except requests.exceptions.HTTPError as e:
                    # Some record classes might not have searches, so we can ignore 404s
                    if e.response.status_code != 404:
                        logger.warning(f"Could not process record class {rc_name}: {e}")
                except Exception as e:
                    logger.error(f"An unexpected error occurred while processing record class {rc_name}: {e}")
        except Exception as e:
            logger.error(f"Failed to retrieve record classes: {e}")


    def _create_method(self, record_class_name, question):
        """
        Creates a method for a given question.
        """
        def method(formatting=None, **kwargs):
            if formatting is None:
                formatting = {"format": "standard", "formatConfig": {"tables": ["default"]}}
            return self.client.get_answer(record_class_name, question['urlSegment'], kwargs, formatting)

        param_docs = "\n".join([f"            {p['name']} ({p['type']}): {p['help']}" for p in question.get('parameters', [])])
        method.__doc__ = f"""
        Executes the '{question['displayName']}' question.

        Args:
            formatting (dict, optional): A dictionary specifying the desired report format.
                                         Defaults to a standard format.
{param_docs}
        """
        return method

    def _sanitize_name(self, name):
        """
        Sanitizes a name to be a valid Python method name.
        """
        return name.replace('-', '_').replace('.', '_')

if __name__ == '__main__':
    # Example usage:
    plasmo_service = WDKService("https://plasmodb.org/plasmo/api")

    # The service will now have dynamically generated methods.
    # For example, to get genes by taxon:
    try:
        # Get the docstring for the dynamically generated method
        # print(plasmo_service.GenesByTaxonGene.__doc__)

        # Execute the search
        response = plasmo_service.GenesByTaxonGene(organism="Plasmodium falciparum 3D7")
        print(response)
    except AttributeError:
        print("Method 'GenesByTaxonGene' not found. The service may have changed.")
    except Exception as e:
        print(f"An error occurred: {e}")

import requests

class WDKClient:
    """
    A client for interacting with the WDK REST API.

    This client provides methods for accessing record classes, questions, and answers
    from a WDK-powered service.

    Args:
        base_url (str): The base URL of the WDK service (e.g., "https://plasmodb.org/plasmo/api").
    """
    def __init__(self, base_url):
        self.base_url = base_url.rstrip('/')
        self.session = requests.Session()

    def get_record_classes(self):
        """
        Retrieves a list of all available record classes.

        Returns:
            list: A list of record class names.

        Example:
            >>> client = WDKClient("https://plasmodb.org/plasmo/api")
            >>> record_classes = client.get_record_classes()
            >>> print(record_classes)
        """
        url = f"{self.base_url}/record-types"
        response = self.session.get(url)
        response.raise_for_status()
        return response.json()

    def get_search_details(self, record_class_name, search_url_segment):
        """
        Retrieves detailed information for a specific search.

        Args:
            record_class_name (str): The name of the record class.
            search_url_segment (str): The URL segment of the search.

        Returns:
            dict: A dictionary containing the search details.
        """
        url = f"{self.base_url}/record-types/{record_class_name}/searches/{search_url_segment}"
        response = self.session.get(url)
        response.raise_for_status()
        return response.json()

    def get_questions_for_record_class(self, record_class_name):
        """
        Retrieves a list of all available questions for a specific record class.

        Args:
            record_class_name (str): The name of the record class.

        Returns:
            list: A list of question names.

        Example:
            >>> client = WDKClient("https://plasmodb.org/plasmo/api")
            >>> questions = client.get_questions_for_record_class("gene")
            >>> print(questions)
        """
        url = f"{self.base_url}/record-types/{record_class_name}/searches"
        response = self.session.get(url)
        response.raise_for_status()
        return response.json()

    def get_record_class(self, name):
        """
        Retrieves detailed information for a specific record class.

        Args:
            name (str): The name of the record class.

        Returns:
            dict: A dictionary containing the record class details.

        Example:
            >>> client = WDKClient("https://plasmodb.org/plasmo/api")
            >>> record_class = client.get_record_class("GeneRecordClasses.GeneRecordClass")
            >>> print(record_class)
        """
        url = f"{self.base_url}/record-types/{name}"
        response = self.session.get(url)
        response.raise_for_status()
        return response.json()


    def get_answer(self, record_class_name, search_name, parameters, formatting):
        """
        Executes a search with the given parameters and retrieves the answer.

        Args:
            record_class_name (str): The name of the record class.
            search_name (str): The name of the search to execute.
            parameters (dict): A dictionary of parameters for the search.
            formatting (dict): A dictionary specifying the desired report format.

        Returns:
            dict: A dictionary containing the answer.
        """
        url = f"{self.base_url}/record-types/{record_class_name}/searches/{search_name}/answer"
        answer_spec = {
            "answerSpec": {
                "questionName": search_name,
                "parameters": parameters,
            },
            "formatting": formatting,
        }
        response = self.session.post(url, json=answer_spec)
        response.raise_for_status()
        return response.json()

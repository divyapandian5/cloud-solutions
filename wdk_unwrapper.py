from wdk_client import WDKClient

class WDKUnwrapper:
    """
    A tool to discover and report the capabilities of a WDK service.
    """
    def __init__(self, base_url: str):
        self.client = WDKClient(base_url)
        self.capabilities = {}

    def discover(self):
        """
        Discovers the record types, searches, parameters, and attributes of the WDK service.
        """
        self.capabilities = {}
        record_types = self.client.get_record_classes()
        for rt_name in record_types:
            self.capabilities[rt_name] = {}
            try:
                searches = self.client.get_questions_for_record_class(rt_name)
                for search in searches:
                    search_name = search['urlSegment']
                    self.capabilities[rt_name][search_name] = {}
                    try:
                        details = self.client.get_search_details(rt_name, search_name)
                        self.capabilities[rt_name][search_name]['parameters'] = details.get('parameters', [])
                        self.capabilities[rt_name][search_name]['attributes'] = details.get('attributes', [])
                        self.capabilities[rt_name][search_name]['tables'] = details.get('tables', [])
                    except Exception as e:
                        print(f"Could not get details for search {search_name}: {e}")
            except Exception as e:
                print(f"Could not get searches for record type {rt_name}: {e}")

    def generate_report(self) -> str:
        """
        Generates a human-readable report of the WDK service's capabilities.
        """
        report = []
        for rt_name, searches in self.capabilities.items():
            report.append(f"Record Type: {rt_name}")
            for search_name, details in searches.items():
                report.append(f"  Search: {search_name}")
                if details.get('parameters'):
                    report.append("    Parameters:")
                    for param in details['parameters']:
                        report.append(f"      - {param['name']} ({param['type']})")
                if details.get('attributes'):
                    report.append("    Attributes:")
                    for attr in details['attributes']:
                        report.append(f"      - {attr['name']}")
                if details.get('tables'):
                    report.append("    Tables:")
                    for table in details['tables']:
                        report.append(f"      - {table['name']}")
            report.append("-" * 20)
        return "\n".join(report)

if __name__ == '__main__':
    # Example usage:
    unwrapper = WDKUnwrapper("https://plasmodb.org/plasmo/api")
    unwrapper.discover()
    report = unwrapper.generate_report()
    print(report)

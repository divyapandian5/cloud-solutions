from wdk_service import WDKService

class WDKTool:
    """
    A tool that wraps the WDKService to be used in an agent-based system.
    """
    def __init__(self, service: WDKService):
        self.service = service

    def __getattr__(self, name):
        """
        Delegates calls to the underlying WDKService instance.
        """
        return getattr(self.service, name)

def create_wdk_tool(base_url: str) -> WDKTool:
    """
    Creates a WDKTool instance for a given WDK service URL.
    """
    service = WDKService(base_url)
    return WDKTool(service)

if __name__ == '__main__':
    # Example usage:
    wdk_tool = create_wdk_tool("https://plasmodb.org/plasmo/api")

    # The tool will now have dynamically generated methods.
    # For example, to get genes by taxon:
    try:
        # Get the docstring for the dynamically generated method
        # print(wdk_tool.GenesByTaxonGene.__doc__)

        # Execute the search
        response = wdk_tool.GenesByTaxonGene(organism="Plasmodium falciparum 3D7")
        print(response)
    except AttributeError:
        print("Method 'GenesByTaxonGene' not found. The service may have changed.")
    except Exception as e:
        print(f"An error occurred: {e}")

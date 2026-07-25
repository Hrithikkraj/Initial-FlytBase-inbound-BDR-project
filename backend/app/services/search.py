from tavily import TavilyClient
from app.core.config import TAVILY_API_KEY


class SearchService:

    def __init__(self):
        self.client = TavilyClient(api_key=TAVILY_API_KEY)

    def company_search(self, company_name: str):

        query = f"""
        {company_name}

        Find:
        - Company overview
        - Recent news
        - Leadership
        - Operations
        - Investments
        - Digital transformation
        """

        response = self.client.search(
            query=query,
            max_results=5
        )

        return response["results"]
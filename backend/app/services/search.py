from tavily import TavilyClient

from app.core.config import TAVILY_API_KEY


class SearchService:

    def __init__(self):
        self.client = TavilyClient(api_key=TAVILY_API_KEY)

    def company_search(self, company_name: str):

        prompt = f"""
Research the company: {company_name}

Collect information about:

1. Company overview
2. Industry
3. Leadership team
4. Recent news
5. Expansion plans
6. Investments
7. Operations
8. Digital transformation initiatives
9. Automation initiatives
10. Drone, robotics, inspection or AI adoption
"""

        response = self.client.search(
            query=prompt,
            max_results=5,
            search_depth="advanced",
        )

        return response.get("results", [])
from app.schemas.research import Research
from app.schemas.lead import Lead

from app.services.search import SearchService
from app.services.llm import LLMService


class ResearchAgent:

    def __init__(self):

        self.search = SearchService()
        self.llm = LLMService()

    def run(self, lead: Lead):

        search_results = self.search.company_search(
            lead["company"]
        )

        research_data = self.llm.summarize_research(
            search_results
        )

        return Research(**research_data)
from app.services.search import SearchService
from app.services.llm import LLMService


class ResearchAgent:

    def __init__(self):
        self.search = SearchService()
        self.llm = LLMService()

    def run(self, lead):

        company = lead.get("company", "")

        search_results = self.search.company_search(company)

        research = self.llm.summarize_research(search_results)

        return research
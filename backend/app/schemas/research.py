from pydantic import BaseModel
from typing import List


class Research(BaseModel):
    company_summary: str
    industry: str
    leadership: List[str]
    recent_news: List[str]
    budget_signals: List[str]
    operational_priorities: List[str]
    recommendation: str
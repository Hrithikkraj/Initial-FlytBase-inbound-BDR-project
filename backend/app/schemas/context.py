from pydantic import BaseModel
from typing import Dict, List


class WorkflowContext(BaseModel):
    raw_email: str

    from app.schemas.lead import Lead

    lead: Lead | None = None
    from app.schemas.qualification import Qualification

    qualification: Qualification | None = None
    research: Dict = {}
    strategy: Dict = {}
    emails: List = []
    case_study: Dict = {}
    partner: Dict = {}
    handoff: Dict = {}
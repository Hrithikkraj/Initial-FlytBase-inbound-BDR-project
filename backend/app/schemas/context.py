from pydantic import BaseModel
from typing import Dict, List

from app.schemas.lead import Lead
from app.schemas.qualification import Qualification


class WorkflowContext(BaseModel):
    raw_email: str

    lead: Lead | None = None
    qualification: Qualification | None = None

    research: Dict = {}
    strategy: Dict = {}
    emails: List = []
    case_study: Dict = {}
    partner: Dict = {}
    handoff: Dict = {}
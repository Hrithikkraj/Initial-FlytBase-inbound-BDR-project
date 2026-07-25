from pydantic import BaseModel
from typing import Optional


class Lead(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    company: Optional[str] = None
    role: Optional[str] = None
    country: Optional[str] = None
    industry: Optional[str] = None

    problem: Optional[str] = None
    timeline: Optional[str] = None
    referral: Optional[str] = None

    sites: Optional[int] = None
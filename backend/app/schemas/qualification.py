from pydantic import BaseModel
from typing import List


class Qualification(BaseModel):
    framework: str
    priority: str
    score: int

    known_information: List[str]
    missing_information: List[str]

    reasoning: str
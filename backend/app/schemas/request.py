from pydantic import BaseModel


class RunRequest(BaseModel):
    email: str
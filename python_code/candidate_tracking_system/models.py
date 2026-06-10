from pydantic import BaseModel
from typing import List
from datetime import date


class Candidate(BaseModel):

    name: str
    department: str
    skills: List[str]
    experience: int

    referred_by: str

    status: str

    client: str

    interviewers: List[str]

    final_decision: str

    created_at: date
from pydantic import BaseModel, Field
from typing import List

class WorkflowState(BaseModel):
    goal: str
    steps: List[str] = Field(default_factory=list)
    current_step: int = 0
    results: List[str] = Field(default_factory=list)
    status: str = "created"
    
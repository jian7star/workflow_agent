import json
from pathlib import Path
from src.state import WorkflowState

class JsonMemory:
    def __init__(self, file_path:str = "workflow_state.json"):
        self.file_path = Path(file_path)

    def save(self, state:WorkflowState):
        with self.file_path.open("w", encoding="utf-8") as f:
            json.dump(state.dict(), f, indent=4)

    def load(self)-> WorkflowState:
        with self.file_path.open("r", encoding="utf-8") as f:
            data = json.load(f)
        return WorkflowState(**data)
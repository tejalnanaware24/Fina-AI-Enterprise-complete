from pydantic import BaseModel
from typing import Dict, Any

class AnalyzeRequest(BaseModel):
    metrics: Dict[str, Any]

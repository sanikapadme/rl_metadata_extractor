from pydantic import BaseModel
from typing import Optional

class MetadataRequest(BaseModel):
    text: str
    format: Optional[str] = "text"

class FeedbackRequest(BaseModel):
    text: str
    tags: list
    reward: int

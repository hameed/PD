from pydantic import BaseModel
from typing import Optional


class ChatRequest(BaseModel):
    user_id: str
    message: str


class ChatResponse(BaseModel):

    intent: str
    answer: str

    request_id: Optional[str] = None

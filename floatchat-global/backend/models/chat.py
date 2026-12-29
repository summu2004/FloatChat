from pydantic import BaseModel, Field
class ChatRequest(BaseModel):
    question: str = Field(min_length=1,max_length=8000)
    session_id: str | None = Field(None,max_length=64)

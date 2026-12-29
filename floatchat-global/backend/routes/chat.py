from fastapi import APIRouter
from backend.models.chat import ChatRequest
from backend.services.chat_service import chat
router=APIRouter()
@router.post('/chat')
def endpoint(request: ChatRequest): return chat(request)

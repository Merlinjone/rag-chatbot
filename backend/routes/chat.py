from fastapi import APIRouter
from models.schemas import ChatRequest
from services.chat_service import ChatService

router = APIRouter()

@router.post("/chat")
def chat(data: ChatRequest):

    return ChatService.process(
        data.question
    )
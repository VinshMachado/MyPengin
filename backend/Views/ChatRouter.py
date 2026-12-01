from fastapi import APIRouter
from Models.ChatRequest import ChatRequest
from Controllers.OllamaController import ollama_chat 
router = APIRouter()

@router.post("/")
async def ChatRouter(chat_request: ChatRequest):
    return await ollama_chat(chat_request.modelName, chat_request.Messages,chat_request.isSpeaking)
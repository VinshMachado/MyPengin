
from Controllers.OllamaController import ollama_chat
from Views.ChatRouter import router as ChatRouter
from fastapi import FastAPI
from Models.ChatRequest import ChatRequest, message

app = FastAPI()


#Chatting Router
app.include_router(ChatRouter, prefix="/api/Chat")







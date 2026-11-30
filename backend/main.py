
from fastapi import FastAPI,Request
from Models.ChatRequest import ChatRequest, message
from dotenv import load_dotenv
import os
import httpx
load_dotenv()

url = os.getenv("OLLAMA_URL")
model = os.getenv("MODEL_NAME")

app = FastAPI()



async def get_llm_response(ModelName: str, Messages:list[message]):

    async with httpx.AsyncClient(timeout=60.0) as client:
        response = await client.post(
        url,
        json={
            "model": ModelName,
            "messages": [
                {
                    "role": "system",
                    "content": "Respond concisely and directly. For Linux operations, provide the appropriate terminal command. For general questions, respond naturally."
                }
            ] + [msg.dict() for msg in Messages],
            "stream": False
        },
    )
    response.raise_for_status()
    return response.json()


@app.post("/Chat")

async def home(chat_request: ChatRequest):
    
    return await get_llm_response(chat_request.modelName, chat_request.Messages)


    
'''
 {
  "model": "llama3.2",
  "messages": [
    { "role": "user", "content": "Why is the sky blue?" }
  ],
  "stream": false
}
'''   


from ollama import AsyncClient
from Models.ChatRequest import message
from Tools.TextToSpeech import Speak

async def ollama_chat(ModelName: str, Messages:list[message],isSpeaking:bool=True):
    client = AsyncClient()
    response = await client.chat(
            model=ModelName,
            messages=[msg.dict() for msg in Messages]+[{"role": "system", "content": "You are a Linux terminal assistant your name is PenGin Your job is to give Only Linux Commands based on the question or Request. if the user is talking general talk general with him"}],
        )
    resText = response.message.content
    if(isSpeaking==True):
        Speak(resText)
    return response
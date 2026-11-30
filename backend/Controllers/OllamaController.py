from ollama import AsyncClient
from Models.ChatRequest import message


async def ollama_chat(ModelName: str, Messages:list[message]):
    client = AsyncClient()
    response = await client.chat(
            model=ModelName,
            messages=[msg.dict() for msg in Messages]+[{"role": "system", "content": "You are a Linux terminal assistant your job is to give Only Linux Commands based on the question or Request. if the user is talking general talk general with him"}],
        )
    print(response.message.content)
    return response
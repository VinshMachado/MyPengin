from pydantic import BaseModel



class message(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    modelName: str
    Messages: list[message]
    isSpeaking: bool=True
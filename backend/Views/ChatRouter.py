from fastapi import APIRouter
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama
from pydantic import BaseModel
from Tools.TextToSpeech import Speak;
from Tools.Commandexecutor import ExecuteInTerminal
from Tools.Commandexecutor import CurrentDirectory; 
import subprocess

router = APIRouter()
llm = ChatOllama(model="hf.co/machadovinish/LinuxTerminalAssistant-GGUF:Q4_K_M", temperature=0.1)


class Message(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    Messages: list[Message]


@router.post("/")
async def ChatRouter(chat_request: ChatRequest):
    msgs = chat_request.Messages
    if not msgs:
        return {"reply": ""}

    # Latest user message
    question = msgs[-1].content

    # Prior conversation formatted as readable text (skip empty or keep last 6 turns)
    prior_msgs = msgs[:-1][-6:]
    context = "\n".join(f"{m.role}: {m.content}" for m in prior_msgs) or "None"

    # 2-tuple ("user", "...") matching your instruction-style prompt
    prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are Pengin a  terminal assistant. If the user asks you to do a task "
        "(open an app, install a package, manage files, check system info, and so on), "
        "reply with only the Linux command that does it, with no explanation. "
        "If the user is just chatting or asking a general question, reply normally in plain text.\n\n"
        "Current Directory: {dir}\n"
        "Context: {context}"
    ),
    (
        "human",
        "{question}"
    )
])


    chain = prompt | llm | StrOutputParser()
    curdir=CurrentDirectory()
    res = await chain.ainvoke({"dir":curdir,"question": question, "context": context})
    data=await ExecuteInTerminal(res)

    return {"reply": data}
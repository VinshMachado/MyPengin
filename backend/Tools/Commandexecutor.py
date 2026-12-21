import subprocess
from Tools.TextToSpeech import Speak;
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser
import shlex

llm = ChatOllama(model="hf.co/machadovinish/LinuxTerminalAssistant-GGUF:Q4_K_M", temperature=0.1)
prompt = ChatPromptTemplate.from_messages([
    ("system", "Provide a short response describing the command execution. Don't repeat the command."),
    ("human", "Executed command: {command}"),
    ("system","command output:{output}")
])
chain = prompt | llm | StrOutputParser()
async def ExecuteInTerminal(command:str):

    try:    
        arr=shlex.split(command)
        output=subprocess.run(arr, capture_output=True, text=True,input="technoblade")

        if output.returncode==0:
            print("exectued successfull")
            res = await chain.ainvoke({"output":output.stdout,"command": command})
            print(res)
            Speak(res)
            return res
        else:
            print(output.stderr)
            Speak("Somthing Went Wrong")

    except:
        Speak(command)
        return command

def CurrentDirectory():
    output=subprocess.run(["pwd"],capture_output=True, text=True,input="technoblade")
    return output.stdout
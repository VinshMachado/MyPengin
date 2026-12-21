
import subprocess
import os
from Tools.TextToSpeech import Speak
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser
import shlex

llm = ChatOllama(
    model="hf.co/machadovinish/LinuxTerminalAssistant-GGUF:Q4_K_M",
    temperature=0.1
)

prompt = ChatPromptTemplate.from_messages([
    ("system", "you are linux terminal assistant pengin"),
   ("system", "Describe what happened after the command was executed. If an application was opened, say which application was opened. If a directory or file was created, mention what was created. If a file was deleted, mention what was deleted. For other commands, briefly explain their result. Keep the response short and natural. Don't repeat the command."),
    ("system", "Executed command: {command}"),
    ("system", "command output:{output}")
])

chain = prompt | llm | StrOutputParser()
Password=os.getenv("System_Pass")

async def ExecuteInTerminal(command: str):

    try:
        arr = shlex.split(command)

        # Expand ~ in command arguments
        arr = [
            os.path.expanduser(arg)
            for arg in arr
        ]

        output = subprocess.run(
            arr,
            capture_output=True,
            text=True,
            input=f"{Password}"
        )

        if output.returncode == 0:
            print("exectued successfull")

            res = await chain.ainvoke({
                "output": output.stdout,
                "command": command
            })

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
    output = subprocess.run(
        ["pwd"],
        capture_output=True,
        text=True,
         input=f"{Password}"
    )

    return output.stdout

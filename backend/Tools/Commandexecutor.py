import subprocess


def ExecuteInTerminal(command:str):
    
    arr=command.split(" ")
    print(arr)

    output=subprocess.run(arr, capture_output=True, text=True,input="technoblade")
    print(type(output))
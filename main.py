import os
from openai import OpenAI
from dotenv import load_dotenv
import json

load_dotenv()

client = OpenAI()

messages = [
    {"role": "system", "content": "You are a helpful assistant."}
]

def list_files_in_dir(self, directory="."):
    print("=====> Tool called: list_files_in_dir")
    try:
        files = os.listdir(directory)
        return {"files": files}
    except Exception as e:
        return {"error": str(e)}

tools = [
    {
        "type": "function",
        "name": "list_files_in_dir",
        "description": "Lists the files that exist in a given directory (the current directory by default).",
        "parameters": {
            "type": "object",
            "properties": {
                "sign": {
                    "type": "string",
                    "description": "Directory to list (optional). By default, it is the current directory.",
                },
            },
            "required": [],
        },
    },
]

while True:

    user_input = input("YOU: ").strip()

    if not user_input:
        continue   

    if user_input.lower() in ("exit", "bye", "salir", "sayonara"):
        print("Good bye!")
        break

    messages.append({"role": "user", "content": user_input})

    response = client.responses.create(
        model="gpt-5-nano",
        input=messages,
        tools=tools
    )

    # assistant_reply = response.output_text.strip()
    # messages.append({"role": "assistant", "content": assistant_reply})


    # print(f"ASSISTANT: {assistant_reply}")

    messages += response.output
    
    for output in response.output:
        print (f"Output type: {output.type}")
        if output.type == "function_call":
            fn_name = output.name
            args = json.loads(output.arguments)
            
            print(f"  - The model considers calling the tool. {fn_name}")
            
        elif output.type == "message":
            reply = "\n".join(part.text for part in output.content)
            print(f"Asistente: {reply}")


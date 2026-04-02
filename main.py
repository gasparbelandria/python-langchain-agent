import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

messages = [
    {"role": "system", "content": "You are a helpful assistant."}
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
        input=messages
    )

    assistant_reply = response.output_text.strip()
    messages.append({"role": "assistant", "content": assistant_reply})


    print(f"ASSISTANT: {assistant_reply}")

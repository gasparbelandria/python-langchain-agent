import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

while True:

    user_input = input("YOU: ").strip()

    if not user_input:
        continue   

    response = client.responses.create(
        model="gpt-5-nano",
        input=user_input
    )

    print(response.output_text)

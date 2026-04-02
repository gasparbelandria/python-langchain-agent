import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()
response = client.responses.create(
    model="gpt-5-nano",
    input="Give me the names of five people who began studying AI decades ago."
)

print(response.output_text)

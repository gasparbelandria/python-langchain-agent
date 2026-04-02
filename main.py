from openai import OpenAI
from dotenv import load_dotenv
from agent import Agent

load_dotenv()

client = OpenAI()
agent = Agent()

while True:

    user_input = input("YOU: ").strip()

    if not user_input:
        continue   

    if user_input.lower() in ("exit", "bye", "salir", "sayonara"):
        print("Good bye!")
        break

    agent.messages.append({"role": "user", "content": user_input})

    while True:
        response = client.responses.create(
            model="gpt-5-nano",
            input=agent.messages,
            tools=agent.tools
        )
        
        called_tool = agent.process_response(response)
        
        #If it wasn't called a tool, we have the final answer.
        if not called_tool:
            break
    


import os
from pathlib import Path
from time import sleep
from dotenv import load_dotenv
from ollama import Client
import re

load_dotenv()

# API
server = os.getenv("OLLAMA_BASE_URL")
apikey = os.getenv("OLLAMA_API_KEY")
client = Client(host=server, headers={"Authorisation": f"Bearer {apikey}"})

# Model
model = os.getenv("OLLAMA_MODEL")

# Tools


def get_product_price(product):
    if (product == 'IPhone 17'):
        return 1000
    if (product == 'IPhone 15'):
        return 500
    else:
        return 0


def calculator(expression):
    try:
        return eval(expression)
    except:
        return 0


tools = {"get_product_price": get_product_price, "calculator": calculator}

# Message
message_system = """You are a shopping assistant. You have these tools get_product_price(product) and calculator(expression)
                    Call tools like this 
                    get_product_price(IPhone 17)
                    calculator(5000-1000)

                    Never write:
                    get_product_price(product=IPhone 17)
                    calculator(expression=5000-1000)

                    Instead Follow these rules:

                    1) Decide what you need to do next
                    2) Call ONLY ONE tool at a time
                    3) After writing an action STOP immediately
                    4) Never guess or invent a tool result
                    5) Wait until you receive an Observation
                    6) Than decide you next action
                    7) After the task is complete give the Final answer

                    Format:
                    Thought: what you need to do
                    Action: tool_name(argument)

                    When Finished:
                    Final Answer : your answer
                    """
message_user = """I have RS 12000. What is the price of IPhone 17. if I buy it how much money is left with me."""


def run_agent(question):
    messages = [{"role": "system", "content": message_system},
                {"role": "user", "content": message_user}]

    for step in range(5):
        print("\n-------------------------------")
        print("STEP", step + 1)
        print("-------------------------------")
        response = client.chat(
            messages=messages, model=model, options={"temperature": 0})
        answer = response.message.content
        print(answer)

        # Agent is Finished
        if "Final Answer:" in answer:
            break

        # Find the Action
        match = re.search(r"Action:\s*(\w+)\((.*?)\)", answer)

        if match:
            tool_name = match.group(1)
            tool_input = match.group(2)
            tool_input = tool_input.strip()
            tool_input = tool_input.strip('"')
            print("Tool Input :: ", tool_input)

        if tool_name in tools:
            print("Tool Name :: ", tool_name)
            tool = tools[tool_name]
            print("Tools :: ", tool)
            observation = tool(tool_input)

        else:
            observation = "Tool not found"

        print("Observation : ", observation)

        messages.append({"role": "assistant", "content": answer})
        messages.append(
            {"role": "user", "content": "Observation : "+str(observation)})


run_agent(message_user)

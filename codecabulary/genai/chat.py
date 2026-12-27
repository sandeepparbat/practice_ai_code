import os
from dotenv import load_dotenv
from ollama import Client


load_dotenv()

# API
server = os.getenv("OLLAMA_BASE_URL")
apikey = os.getenv("OLLAMA_API_KEY")
client = Client(host=server, headers={"Authorisation": f"Bearer {apikey}"})

# Model
model = os.getenv("OLLAMA_MODEL")

message_context = []

while True:
    user_input = input("You > ").strip()

    if user_input.lower() in {"exit", "quit", "bye"}:
        break

    message_context.append({
        "role": "user",
        "content": user_input
    })

    response = client.chat(model=model, messages=message_context)

    assistant_message = response.message.content
    print("Assistant > ", assistant_message)

    message_context.append({
        "role": "assistant",
        "content": assistant_message
    })

    print("Message Context ::", message_context)

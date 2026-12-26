import os
from dotenv import load_dotenv
from ollama import Client

load_dotenv()

# API
server = os.getenv("OLLAMA_BASE_URL")
api_key = os.getenv("OLLAMA_API_KEY")
client = Client(host=server, headers={"Authorisation": f"Bearer{api_key}"})

# Model
model = os.getenv("OLLAMA_MODEL")

# Prompt
message_system = {"role": "system",
                  "content": "You are a brand manager who will suggest name for my food company. Name should be in one words only."}
message_user = {"role": "user",
                "content": "Suggest name for my Clothing Company which is I am about to start"}
messages = [message_system, message_user]

# Response
response = client.chat(
    model=model,
    messages=messages,
    options={
        "temperature": 0.9,
        "num_ctx": 4096,
        "num_predict": 256,
        "keep_alive": "30m",
    },
)
print(response.message.content)

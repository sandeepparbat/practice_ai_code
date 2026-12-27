import os
from dotenv import load_dotenv
from ollama import Client

load_dotenv()

# API
base_url = os.getenv("OLLAMA_BASE_URL")
api_key = os.getenv("OLLAMA_API_KEY")

headers = {"Authorization": f"Bearer {api_key}"} if api_key else None
client = Client(host=base_url, headers=headers)

# Model
model = os.getenv("OLLAMA_MODEL")

# Message
message_user = "Explain LLM and GPT in word by word and explain in 1000 words max. Each for very bigineer class 5 student who have neverseen programs"

messages = [{"role": "user", "content": message_user}]

# Response
response = client.chat(model=model, messages=messages,
                       stream=True,)  # type: ignore


for chunk in response:
    content = chunk.message.content
    if content:
        print(content, end="", flush=True)

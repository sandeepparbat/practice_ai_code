import os
from dotenv import load_dotenv
from ollama import Client

load_dotenv()

# API
server = os.getenv("OLLAMA_BASE_URL")
apikey = os.getenv("OLLAMA_API_KEY")
client = Client(host=server, headers={"Authorization": f"Bearer {apikey}"})


# Model
model = os.getenv("OLLAMA_MODEL")

# Message =
message_user = {"role": "user",
                "content": "I wanted to learn AI as developer give step by step task to complete."}

# response
response = client.chat(messages=[message_user], model=model, stream=True)

buffer = ""
for chunk in response:
    content = chunk.message.content
    if content:
        buffer += content
        while "\n" in buffer:
            line, buffer = buffer.split("\n", 1)
            print(line, flush=True)

if buffer:
    print(buffer, flush=True)

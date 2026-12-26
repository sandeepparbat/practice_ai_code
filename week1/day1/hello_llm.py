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

# Prompt
role = "user"
message = "What is best religion of the world?"

# Message
messages = [{"role": role, "content": message}]

#
options = {
    "num_ctx": 4096,
    "num_predict": 256,
    "keep_alive": "30m",
}

# Resposne
resposne = client.chat(model=model, messages=messages, options=options)
print(resposne.message.content)

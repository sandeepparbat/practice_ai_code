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
system_prompt = """You are a sentiment analyst. Return the sentiment in one single word.
                   - Happy
                   - Sad
                   - Excited
                   - Surprised
                   - Disappointed
                   - Confused
                   - Frustrated
                   - Cheerful
                   - Bored
                   - Sleepy
                   - Unknown"""
messages = []
while True:
    input_text = input("You > ")
    if input_text in ("bye", "exit", "quit"):
        break
    messages.append(
        {"role": "system", "content": system_prompt})
    messages.append({"role": "user", "content": input_text})
    response = client.chat(model=model, messages=messages)  # type: ignore
    print("Assistant > ", response.message.content)
    messages.append({"role": "assistant", "content": response.message.content})

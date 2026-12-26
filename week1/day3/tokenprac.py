import os
from dotenv import load_dotenv
from ollama import Client

load_dotenv()

# API
server = os.getenv("OLLAMA_BASE_URL")
api_key = os.getenv("OLLAMA_API_KEY")
client = Client(host=server, headers={"Authorisation": f"Bearer {api_key}"})

# Model
model = os.getenv("OLLAMA_MODEL")

# Messages
role = "user"
prompt1 = "Hi How are you?"
prompt2 = "Explain time travel in details."
prompt3 = "Write 300 words for impact of AI in our life."

prompts = [prompt1, prompt2, prompt3]

for prompt in prompts:
    message = {"role": role, "content": prompt}
    messages = [message]
    response = client.chat(model=model, messages=messages)
    print(f"Prompt : {prompt} ->  Token Used : {response.prompt_eval_count}  Completion Token Used: {response.eval_count}  Totak Token : {response.prompt_eval_count+response.eval_count}")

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

# Message
message_system = {"role": "system", "content": ""
                  "  Role : You are a customer support AI Assistantr ."
                  "  Task : You have to classify the error provided by user."
                  "  Constraints : YOu have to give answer in one words. It should be cetegorised into BILLING, TECHNICAL, REFUND"
                  "  Output Format : REFUND "
                  "  Exmaple : If user is asking his money put it under refund"
                  "  Fallback : If user is aking anything other than its product, put it under Others"}
message_user = {"role": "user",
                "content": "My name is Sandeep Parbat. I am crying"}

# Response
response = client.chat(model=model, messages=[message_system, message_user])

print(response.message.content)

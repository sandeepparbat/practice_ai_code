import os
import json
from dotenv import load_dotenv
from pydantic import BaseModel
from ollama import Client


class Ticket(BaseModel):
    name: str
    email: str
    phone: str
    location: str
    issue: str


load_dotenv()
# API
server = os.getenv("OLLAMA_BASE_URL")
apikey = os.getenv("OLLAMA_API_KEY")
client = Client(host=server, headers={"Authorisation": f"Bearer {apikey}"})


# Model
model = os.getenv("OLLAMA_MODEL")

# Message
message_system = {"role": "system",
                  "content": "You are a ticket Manager. You have to create JSON from the user input in Ticket Schema format"}
message_user = {"role": "user", "content": "My name is Sandeep Parbat. I live in Noida. My mobile number is 1234567890. My email is abc@abc.com. I have a mobile phone and my screen is broken"}

# Response
response = client.chat(model=model, messages=[
                       message_system, message_user], format=Ticket.model_json_schema(), options={"temperature": 0})

content = response.message.content
datafile = json.loads(content)
ticket = Ticket(**datafile)

print(ticket.email)

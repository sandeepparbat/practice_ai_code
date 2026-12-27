import os
from dotenv import load_dotenv
from ollama import Client
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel


load_dotenv()

# API
base_url = os.getenv("OLLAMA_BASE_URL")
api_key = os.getenv("OLLAMA_API_KEY")

headers = {"Authorization": f"Bearer {api_key}"} if api_key else None
client = Client(host=base_url, headers=headers)

# Model
model = os.getenv("OLLAMA_MODEL")

app = FastAPI()

templates = Jinja2Templates(directory="template")

messages = []


class ChatRequest(BaseModel):
    message: str


@app.get(path="/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={},
    )


@app.post(path="/chat")
def chat(chat: ChatRequest):
    messages.append({"role": "user", "content": chat.message})

    response = client.chat(model=model, messages=messages)
    bot_reply = response.message.content
    messages.append({"role": "assistant", "content": bot_reply})
    return {"reply": bot_reply}

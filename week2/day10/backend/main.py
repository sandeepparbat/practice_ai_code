from dotenv import load_dotenv
from fastapi import FastAPI
from ollama import Client
from pathlib import Path
from pypdf import PdfReader
from pydantic import BaseModel


load_dotenv()

# API
server = os.getenv("OLLAMA_BASE_URL")
apikey = os.getenv("OLLAMA_API_KEY")
client = Client(host=server, headers={"Authorization": f"Bearer {apikey}"})


# Model
model = os.getenv("OLLAMA_MODEL")


app = FastAPI()


def read_pdf(file_path: Path):
    reader = PdfReader(file_path)
    text = ""

    for pages in reader.pages:
        page_text = pages.extract_text()
        if page_text:
            text += page_text+"\n"

    return text


@app.get("/")
def home():
    resume_text = read_pdf(Path("Resume.pdf"))
    print(resume_text)
    return {
        "message": "Resume Parsed"
    }

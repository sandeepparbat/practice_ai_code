import os
from dotenv import load_dotenv
from ollama import Client
from pydantic import BaseModel, Field
from pypdf import PdfReader
from docx import Document
from pathlib import Path


load_dotenv()

# API
server = os.getenv("OLLAMA_BASE_URL")
apikey = os.getenv("OLLAMA_API_KEY")
client = Client(host=server, headers={"Authorisation": f"Bearer {apikey}"})

# Model
model = os.getenv("OLLAMA_MODEL")

with open("job_description.txt", "r", encoding="utf-8") as file:
    content = file.read()
job_description = content


class JobDescription(BaseModel):
    role: str
    required_skills: list[str]
    preferred_skills: list[str]
    minimum_experience: float | None
    education_requirement: list[str]
    responsibilities: list[str]


jobd_message_system = """You are expert HR assistant. Your job is to analyse job description and extract structured information from them. Return ONLY valid JSON
                          IMPORTANT 
                          1) Do not return the schema itself
                          2) Do not invent fields by yourself
                          3) Do not invent information by yourself.
                          4) if values are not there out null or empty list, don't put value by yourself"""
jobd_message_user = f"""Analyse the Job Description provided {job_description}"""

messages = [{"role": "system", "content": jobd_message_system},
            {"role": "user", "content": jobd_message_user}]

response = client.chat(
    model=model,
    messages=messages,
    format=JobDescription.model_json_schema(),
)
job_desc_response = JobDescription.model_validate_json(
    response.message.content)


class Match_Result(BaseModel):
    candidate_name: str
    score: float
    description: str


class Experience(BaseModel):
    company: str | None = None
    role: str | None = None
    duration: str | None = None
    description: str | None = None
    skills_used: list[str] = []


class Resume(BaseModel):
    name: str | None = None
    email: str | None = None
    phone: str | None = None
    total_experience_years: float | None = None
    skills: list[str] = []
    experiences: list[Experience] = []
    education: list[str] = []
    projects: list[str] = []
    certification: list[str] = []


def read_pdf(file_path):
    reader = PdfReader(file_path)
    text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text+"\n"
    return text


def read_docx(file_path):
    document = Document(file_path)
    text = ""
    for paragraph in document.paragraphs:
        if paragraph.text.strip():
            text += paragraph.text+"\n"

    for table in document.tables:
        for rows in table.rows:
            for cell in rows.cells:
                if cell.text.strip():
                    text += cell.text+"\n"

    return text


def read_resume(file_path):
    if file_path.suffix.lower() == ".pdf":
        return read_pdf(file_path)
    elif file_path.suffix.lower() == ".docx":
        return read_docx(file_path)
    else:
        return None


def parse_resume(resume_text):
    resume_message_system = """You are a export resume parser. Extract information from the resume text based on its meaning not on its section heading.
                            Different resume may have different heading, For Examples: Experience, Professional Expreience, Work History, Employment, Interships are all same.
                            Skills may also apprear as skills section, expreience, projects etc.
                            Only return answer valid JSON schema.
                            IMPORTANT
                            1) Don't invert new fields
                            2) Don't invent new information
                            3) If you cannot find any value put null or empty string
                            4) Extract skills mentioned in entire resume"""
    resume_message_user = f"""Parse the following resume :: {resume_text}"""
    messages = [{"role": "system", "content": resume_message_system}, {
        "role": "user", "content": resume_message_user}]
    response = client.chat(model=model, messages=messages,
                           format=Resume.model_json_schema(),)
    resume = Resume.model_validate_json(response.message.content)
    return resume


def final_score(job_desc_response, parsed_resume):
    final_score_message_system = f"""You are a HR recuriter. Campare the Job Description with candidate resume. Return the resuult is JSON format. 
                                        Example for response format
                                        Name: ABC
                                        Score: 25%
                                        Description : 10 words why candidate gota that score
                                        Give description in 10 words.
                                          1) Don't invert new fields
                                          2) Don't invent new information
                                          3) If you cannot find any value put null or empty string
                                          4) Extract skills mentioned in entire resume"""
    final_score_message_user = f"""JOB DESCRIPTION {job_desc_response} and Resume of the candidate {parsed_resume}"""
    messages = [{"role": "system", "content": final_score_message_system}, {
        "role": "user", "content": final_score_message_user}]
    response = client.chat(model=model, messages=messages,
                           format=Match_Result.model_json_schema(),)
    final_score = Match_Result.model_validate_json(response.message.content)
    return final_score


# print(job_desc_response)
# print("-----------------------------------------------------------------------------------------------------------------------------------")
resume_folder = Path("resumes")
all_results = []
for file_path in resume_folder.iterdir():
    if file_path.suffix.lower() not in [".pdf", ".docx"]:
        continue
    print("Processing :: "+file_path.name)
    resume_text = read_resume(file_path)
    parsed_resume = parse_resume(resume_text)
    # print(parsed_resume)
    # print("------------------------------------------------------------------------------------------------------------------------------")
    result = final_score(job_desc_response, parsed_resume)
    # print(result)
    # print("------------------------------------------------------------------------------------------------------------------------------")
    all_results.append(result)

all_results.sort(key=lambda candidate: candidate.score, reverse=True)
for res in all_results:
    print(res)

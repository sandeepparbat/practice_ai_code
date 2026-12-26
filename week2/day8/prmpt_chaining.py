import os
from pathlib import Path
from time import sleep
from dotenv import load_dotenv
from ollama import Client


load_dotenv()

# API
server = os.getenv("OLLAMA_BASE_URL")
apikey = os.getenv("OLLAMA_API_KEY")
client = Client(host=server, headers={"Authorisation": f"Bearer {apikey}"})

# Model
model = os.getenv("OLLAMA_MODEL")

JD = """You are hiring a backend Java/Python Developer
        Requirements:
        - Strong Java or Python Skill
        - Fast API, Spring boot
        - PostgresSql
        - Dokcer
        - Kubernetes
        - AWS/Azure
        - REST APIs
        - 2+ years of experience
        
"""

RESUME = """ Name: Rahul Sharma
           Experience : 3 years as Software Developer
           Skills: Python, FastAPI, MySQL, Docker, Git, AWS CI/CD
           Projects: Built a food delivery Application using FastAPI and MySql
                     used Code Repository as Git and Deployed it on AWS using Docker Image.
             
        """


def ask_llm(message_system, message_user):
    messages = [{"role": "system", "content": message_system},
                {"role": "user", "content": message_user},]
    response = client.chat(messages=messages, model=model)
    print(response.message.content)
    return response.message.content


def step1_resume_extraction():
    # Extract Skills from resume
    print("Step 1 : Extracting the skills from Resume ")
    message_system = """You are a professional HR assistant. Extract the Skills from candidate resume provided. Only return the skills no other information. Just give Skills of Resume : comma seperated. Don't invent any skill by your self"""
    message_user = f"""Extract the skills from ths resume {RESUME}"""
    return ask_llm(message_system, message_user)


def step2_jd_extraction():
    # Extract Skills from JD
    print("Step 2 : Extracting the skills from JD ")
    message_system = """You are a professional HR assistant. Extract the Skills from candidate Jd provided. Only return the skills no other information. Just give Skills of JD : comma seperated. Don't invent any skill by your self"""
    message_user = f"""Extract the skills from ths JD {JD}"""
    return ask_llm(message_system, message_user)


def step3_match(candidate_resume_skills, job_description_skills):
    # Extract Skills from JD
    print("Step 3 : Match and UnMatching , providing score and verdict for candidate selection: ")
    message_system = """You are a professional HR assistant. Compare the Skills of candidate with Jd skills provided and produce the final score between 1 and 10. 
    Also produce the short verdict of why or why not candidate is fit for his role.
    Only return the score and verdict no other information. Just give Match and Unmatch Skills of Resume aznd JD: comma seperated. Don't invent any skill by your self"""
    message_user = f"""Compare and match the JD skills: {job_description_skills} , Candidate skills: {candidate_resume_skills}"""
    return ask_llm(message_system, message_user)


candidate_resume_skills = step1_resume_extraction()
job_description_skills = step2_jd_extraction()
score = step3_match(candidate_resume_skills, job_description_skills)

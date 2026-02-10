from fastapi import FastAPI, UploadFile, File, Form
from model import match_resume
import PyPDF2

app = FastAPI(title="AI Resume Screening API")

def read_pdf(file):
    reader = PyPDF2.PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

@app.post("/match")
async def match(
    resume: UploadFile = File(...),
    job_description: str = Form(...)
):
    resume_text = read_pdf(resume.file)
    score = match_resume(resume_text, job_description)

    return {
        "match_score": score,
        "status": "High Match" if score >= 70 else "Low Match"
    }

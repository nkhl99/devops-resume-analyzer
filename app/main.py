from fastapi import FastAPI, UploadFile, File
import os

from app.services.parser import extract_text_from_pdf
from app.services.analyzer import analyze_resume

app = FastAPI()

UPLOAD_DIR = "uploads"

os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.get("/")
def home():
    return {"message": "DevOps Resume Analyzer API"}


@app.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...)):
    
    file_path = f"{UPLOAD_DIR}/{file.filename}"

    with open(file_path, "wb") as f:
        content = await file.read()
        f.write(content)

    extracted_text = extract_text_from_pdf(file_path)

    analysis = analyze_resume(extracted_text)

    return {
        "filename": file.filename,
        "analysis": analysis
    }
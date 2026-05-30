from fastapi import FastAPI, UploadFile, File
import os

from app.workers.tasks import process_resume
from app.workers.celery_app import celery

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

    task = process_resume.delay(file_path)

    return {
        "message": "Resume uploaded successfully",
        "task_id": task.id
    }

@app.get("/analysis/{task_id}")
def get_analysis(task_id: str):

    task_result = celery.AsyncResult(task_id)

    return {
        "task_id": task_id,
        "status": task_result.status,
        "result": task_result.result
    }
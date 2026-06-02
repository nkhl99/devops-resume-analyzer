from fastapi import FastAPI, UploadFile, File
from contextlib import asynccontextmanager
import os

from app.workers.tasks import process_resume
from app.workers.celery_app import celery

from app.services.storage import upload_file
from app.services.storage import create_bucket_if_not_exists

from fastapi.middleware.cors import CORSMiddleware


@asynccontextmanager
async def lifespan(app: FastAPI):

    create_bucket_if_not_exists()

    yield

    print("Application shutting down")


app = FastAPI(
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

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

    object_key = upload_file(
        file_path,
        file.filename
    )

    task = process_resume.delay(
        object_key
    )

    return {
        "message": "Resume uploaded successfully",
        "task_id": task.id
    }

@app.get("/analysis/{task_id}")
def get_analysis(task_id: str):

    task_result = celery.AsyncResult(task_id)

    if task_result.state == "PENDING":

        return {
            "status": "PENDING"
        }

    if task_result.state == "SUCCESS":

        return {
            "status": "SUCCESS",
            "result": task_result.result
        }

    if task_result.state == "FAILURE":

        return {
            "status": "FAILURE",
            "error": str(task_result.result)
        }

    return {
        "status": task_result.state
    }

@app.get("/health")
def health():

    return {
        "status": "healthy"
    }

@app.get("/version")
def version():

    return {
        "app": "resume-analyzer",
        "version": "1.0.0"
    }
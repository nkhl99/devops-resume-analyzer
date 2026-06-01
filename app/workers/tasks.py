import os

from app.workers.celery_app import celery

from app.services.parser import extract_text_from_pdf
from app.services.analyzer import analyze_resume

from app.services.storage import download_file


@celery.task
def process_resume(object_key: str):

    print(f"Processing object: {object_key}")

    os.makedirs(
        "temp",
        exist_ok=True
    )

    local_path = f"temp/{object_key}"

    download_file(
        object_key,
        local_path
    )

    extracted_text = extract_text_from_pdf(
        local_path
    )

    print("PDF parsed successfully")

    analysis = analyze_resume(
        extracted_text
    )

    print("Analysis completed")

    return analysis
from app.workers.celery_app import celery

from app.services.parser import extract_text_from_pdf
from app.services.analyzer import analyze_resume


@celery.task
def process_resume(file_path: str):

    print(f"Processing file: {file_path}")

    extracted_text = extract_text_from_pdf(file_path)

    print("PDF parsed successfully")

    analysis = analyze_resume(extracted_text)

    print("Analysis completed")

    return analysis
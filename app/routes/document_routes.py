from fastapi import APIRouter, UploadFile, File
import shutil
import os

from app.services.ocr_service import extract_text_from_pdf
from app.services.nlp_service import extract_entities

router = APIRouter(prefix="/documents", tags=["Documents"])

UPLOAD_FOLDER = "uploads"

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    # Save file locally
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Extract text
    text = extract_text_from_pdf(file_path)

    # Extract entities
    entities = extract_entities(text)

    return {
        "filename": file.filename,
        "extracted_text_preview": text[:500],
        "entities": entities
    }
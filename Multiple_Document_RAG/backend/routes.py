
import shutil
import uuid
from pathlib import Path

from fastapi import APIRouter, UploadFile, File, HTTPException

router = APIRouter()

# Upload folder location
BASE_DIR = Path(__file__).resolve().parent.parent
UPLOAD_DIR = BASE_DIR / "uploads"

UPLOAD_DIR.mkdir(exist_ok=True)

ALLOWED_EXTENSIONS = [".pdf", ".txt", ".docx"]


@router.post("/upload")
async def upload_documents(files: list[UploadFile] = File(...)):

    uploaded_files = []

    for file in files:

        extension = Path(file.filename).suffix.lower()

        if extension not in ALLOWED_EXTENSIONS:
            raise HTTPException(
                status_code=400,
                detail=f"Unsupported file: {file.filename}"
            )

        # Generate unique filename
        new_filename = f"{uuid.uuid4().hex}{extension}"

        file_path = UPLOAD_DIR / new_filename

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        uploaded_files.append({
            "original_name": file.filename,
            "saved_name": new_filename
        })

    return {
        "message": "Documents uploaded successfully",
        "total_files": len(uploaded_files),
        "files": uploaded_files
    }
 
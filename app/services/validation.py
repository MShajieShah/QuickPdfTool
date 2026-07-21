from pathlib import Path

from fastapi import UploadFile
from pypdf import PdfReader

from app.config import ALLOWED_PDF_MIME_TYPES, MAX_UPLOAD_BYTES
from app.services.storage import random_pdf_path

PDF_HEADER = b"%PDF-"
CHUNK_SIZE = 1024 * 1024


class UploadValidationError(ValueError):
    """Raised when an uploaded file is not a usable PDF."""


async def save_valid_pdf(upload: UploadFile, job_dir: Path, index: int) -> Path:
    filename = upload.filename or "upload.pdf"
    if not filename.lower().endswith(".pdf"):
        raise UploadValidationError(f"{filename} must use the .pdf extension.")

    if upload.content_type and upload.content_type not in ALLOWED_PDF_MIME_TYPES:
        raise UploadValidationError(f"{filename} is not a PDF upload.")

    if upload.size is not None and upload.size > MAX_UPLOAD_BYTES:
        raise UploadValidationError(f"{filename} is larger than the 50 MB limit.")

    target = random_pdf_path(job_dir, index)
    total = 0
    header = b""

    with target.open("wb") as output:
        while chunk := await upload.read(CHUNK_SIZE):
            if not header:
                header = chunk[: len(PDF_HEADER)]

            total += len(chunk)
            if total > MAX_UPLOAD_BYTES:
                target.unlink(missing_ok=True)
                raise UploadValidationError(f"{filename} is larger than the 50 MB limit.")

            output.write(chunk)

    await upload.close()

    if total == 0:
        target.unlink(missing_ok=True)
        raise UploadValidationError(f"{filename} is empty.")

    if header != PDF_HEADER:
        target.unlink(missing_ok=True)
        raise UploadValidationError(f"{filename} is not a valid PDF.")

    try:
        reader = PdfReader(str(target))
        if reader.is_encrypted:
            raise UploadValidationError(f"{filename} is encrypted and cannot be merged yet.")
        if len(reader.pages) == 0:
            raise UploadValidationError(f"{filename} has no pages.")
    except UploadValidationError:
        raise
    except Exception as exc:
        raise UploadValidationError(f"{filename} could not be read as a PDF.") from exc

    return target

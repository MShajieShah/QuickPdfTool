from __future__ import annotations

from pathlib import Path
from typing import List

from fastapi import APIRouter, Depends, File, HTTPException, Request, UploadFile, status
from fastapi.responses import FileResponse
from starlette.background import BackgroundTask

from app.config import MAX_MERGE_FILES
from app.services.cleanup import remove_job_dir
from app.services.pdf import merge_pdfs
from app.services.rate_limit import merge_rate_limiter, rate_limited
from app.services.storage import create_job_dir
from app.services.validation import UploadValidationError, save_valid_pdf
from app.seo import tool_page_seo
from app.web import templates


router = APIRouter()


@router.get("/merge-pdf")
async def merge_pdf_page(request: Request):
    seo = tool_page_seo(request, "merge-pdf")
    return templates.TemplateResponse(
        request,
        "merge_pdf.html",
        {
            **seo,
            "error": None,
        },
    )


@router.post("/merge-pdf", dependencies=[Depends(rate_limited(merge_rate_limiter))])
async def merge_pdf(files: List[UploadFile] = File(...)):
    if len(files) < 2:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Upload at least two PDF files to merge.",
        )

    if len(files) > MAX_MERGE_FILES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Upload no more than {MAX_MERGE_FILES} PDFs at once.",
        )

    job_dir = create_job_dir()

    try:
        saved_files: List[Path] = []
        for index, upload in enumerate(files, start=1):
            saved_files.append(await save_valid_pdf(upload, job_dir, index))

        output_path = job_dir / "merged.pdf"
        merge_pdfs(saved_files, output_path)
    except UploadValidationError as exc:
        remove_job_dir(job_dir)
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc
    except Exception as exc:
        remove_job_dir(job_dir)
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="We could not merge those PDFs. Try different files.",
        ) from exc

    return FileResponse(
        path=output_path,
        filename="merged.pdf",
        media_type="application/pdf",
        background=BackgroundTask(remove_job_dir, job_dir),
    )

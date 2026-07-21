from __future__ import annotations

import secrets
import subprocess
from pathlib import Path
from typing import Callable, Dict, List

from fastapi import APIRouter, Depends, File, Form, HTTPException, Request, UploadFile, status
from fastapi.responses import FileResponse
from starlette.background import BackgroundTask

from app.config import MAX_UPLOAD_BYTES
from app.services.cleanup import remove_job_dir
from app.services.pdf import (
    add_page_numbers,
    add_text_watermark,
    apply_editor_operations,
    compare_pdfs,
    compress_pdf,
    crop_pdf,
    extract_pages,
    html_to_pdf,
    images_to_pdf,
    office_to_pdf,
    ocr_pdf,
    pdf_to_csv,
    pdf_to_docx,
    pdf_to_images,
    pdf_to_outline_txt,
    pdf_to_txt,
    protect_pdf,
    redact_pdf,
    remove_pages,
    remove_watermark_text,
    reorder_pages,
    repair_pdf,
    rotate_pdf,
    sign_pdf,
    split_pdf,
    txt_to_pdf,
    unlock_pdf,
)
from app.services.rate_limit import merge_rate_limiter, rate_limited
from app.services.storage import create_job_dir
from app.services.validation import UploadValidationError, save_valid_pdf
from app.seo import tool_page_seo
from app.web import templates

router = APIRouter()


TOOL_PAGES: Dict[str, dict] = {
    "split-pdf": {
        "title": "Split PDF",
        "category": "Organize PDF",
        "description": "Split one PDF into multiple files by page ranges.",
        "fields": [{"name": "ranges", "label": "Page ranges", "placeholder": "1-2,3-5", "required": True}],
    },
    "rotate-pdf": {
        "title": "Rotate PDF",
        "category": "Organize PDF",
        "description": "Rotate all pages or selected pages by 90, 180, or 270 degrees.",
        "fields": [
            {"name": "degrees", "label": "Degrees", "placeholder": "90", "required": True},
            {"name": "ranges", "label": "Pages (optional)", "placeholder": "1,3-5", "required": False},
        ],
    },
    "extract-pages": {
        "title": "Extract Pages",
        "category": "Organize PDF",
        "description": "Create a new PDF from selected pages.",
        "fields": [{"name": "ranges", "label": "Pages to extract", "placeholder": "1,4-6", "required": True}],
    },
    "remove-pages": {
        "title": "Remove Pages",
        "category": "Organize PDF",
        "description": "Remove unwanted pages from a PDF.",
        "fields": [{"name": "ranges", "label": "Pages to remove", "placeholder": "2,5-7", "required": True}],
    },
    "page-numbers": {
        "title": "Add Page Numbers",
        "category": "Edit PDF",
        "description": "Stamp page numbers onto every PDF page.",
        "fields": [{"name": "position", "label": "Position", "placeholder": "bottom-center", "required": False}],
    },
    "watermark-pdf": {
        "title": "Watermark PDF",
        "category": "Edit PDF",
        "description": "Apply a diagonal text watermark to each page.",
        "fields": [{"name": "text", "label": "Watermark text", "placeholder": "CONFIDENTIAL", "required": True}],
    },
    "compress-pdf": {
        "title": "Compress PDF",
        "category": "Optimize PDF",
        "description": "Reduce PDF size with Ghostscript when available, or rewrite the PDF as a fallback.",
        "fields": [],
    },
    "repair-pdf": {
        "title": "Repair PDF",
        "category": "Optimize PDF",
        "description": "Rewrite a PDF with a tolerant parser to repair common structure issues.",
        "fields": [],
    },
    "images-to-pdf": {
        "title": "Images to PDF",
        "category": "Convert PDF",
        "description": "Convert JPG or PNG images into one PDF.",
        "fields": [],
        "accept": "image/png,image/jpeg,.png,.jpg,.jpeg",
        "multiple": True,
    },
    "pdf-to-images": {
        "title": "PDF to Images",
        "category": "Convert PDF",
        "description": "Export PDF pages as PNG images in a ZIP file.",
        "fields": [],
    },
    "html-to-pdf": {
        "title": "HTML to PDF",
        "category": "Convert PDF",
        "description": "Render HTML text into a PDF document.",
        "fields": [{"name": "html", "label": "HTML content", "placeholder": "<h1>Hello</h1>", "required": True, "textarea": True}],
        "needs_file": False,
    },
    "office-to-pdf": {
        "title": "Office to PDF",
        "category": "Convert PDF",
        "description": "Convert Word, Excel, or PowerPoint files using LibreOffice when installed.",
        "fields": [],
        "accept": ".doc,.docx,.xls,.xlsx,.ppt,.pptx",
    },
    "pdf-to-office": {
        "title": "PDF to Office",
        "category": "Convert PDF",
        "description": "Best-effort PDF text export to a DOCX file.",
        "fields": [],
    },
    "protect-pdf": {
        "title": "Protect PDF",
        "category": "PDF Security",
        "description": "Add password protection to a PDF.",
        "fields": [{"name": "password", "label": "Password", "placeholder": "Enter password", "required": True}],
    },
    "unlock-pdf": {
        "title": "Unlock PDF",
        "category": "PDF Security",
        "description": "Remove PDF password protection when you know the password.",
        "fields": [{"name": "password", "label": "Password", "placeholder": "Current password", "required": True}],
    },
    "sign-pdf": {
        "title": "Sign PDF",
        "category": "PDF Security",
        "description": "Place a visible text signature on every page.",
        "fields": [{"name": "signature", "label": "Signature text", "placeholder": "Your Name", "required": True}],
    },
    "ocr-pdf": {
        "title": "OCR PDF",
        "category": "PDF Intelligence",
        "description": "Run OCRmyPDF when installed to make scanned pages searchable.",
        "fields": [],
    },
    "redact-pdf": {
        "title": "Redact PDF",
        "category": "PDF Intelligence",
        "description": "Search and permanently redact matching text.",
        "fields": [{"name": "text", "label": "Text to redact", "placeholder": "Secret", "required": True}],
    },
    "compare-pdf": {
        "title": "Compare PDF",
        "category": "PDF Intelligence",
        "description": "Compare two PDFs and download a ZIP summary report.",
        "fields": [],
        "multiple": True,
        "min_files": 2,
        "max_files": 2,
    },
    "reorder-pages": {
        "title": "Reorder Pages",
        "category": "Organize PDF",
        "description": "Rearrange pages using a custom order such as 3,1,2 or 5-7,1-3.",
        "fields": [{"name": "ranges", "label": "New page order", "placeholder": "3,1,2,4", "required": True}],
    },
    "crop-pdf": {
        "title": "Crop PDF",
        "category": "Organize PDF",
        "description": "Crop equal margins from every page. Enter margin size in points (72 points ≈ 1 inch).",
        "fields": [{"name": "degrees", "label": "Margin (points)", "placeholder": "36", "required": False}],
    },
    "remove-watermark": {
        "title": "Remove Watermark",
        "category": "Edit PDF",
        "description": "Permanently remove matching watermark text from the PDF.",
        "fields": [{"name": "text", "label": "Watermark text to remove", "placeholder": "CONFIDENTIAL", "required": True}],
    },
    "word-to-pdf": {
        "title": "Word to PDF",
        "category": "Convert PDF",
        "description": "Convert DOC or DOCX files to PDF using LibreOffice when installed.",
        "fields": [],
        "accept": ".doc,.docx",
    },
    "excel-to-pdf": {
        "title": "Excel to PDF",
        "category": "Convert PDF",
        "description": "Convert XLS or XLSX spreadsheets to PDF using LibreOffice when installed.",
        "fields": [],
        "accept": ".xls,.xlsx",
    },
    "ppt-to-pdf": {
        "title": "PPT to PDF",
        "category": "Convert PDF",
        "description": "Convert PPT or PPTX slideshows to PDF using LibreOffice when installed.",
        "fields": [],
        "accept": ".ppt,.pptx",
    },
    "pdf-to-word": {
        "title": "PDF to Word",
        "category": "Convert PDF",
        "description": "Best-effort export of PDF text into an editable DOCX file.",
        "fields": [],
    },
    "pdf-to-excel": {
        "title": "PDF to Excel",
        "category": "Convert PDF",
        "description": "Export extracted PDF text into a CSV file for spreadsheet use.",
        "fields": [],
    },
    "pdf-to-ppt": {
        "title": "PDF to PPT",
        "category": "Convert PDF",
        "description": "Export PDF text as a plain-text outline you can paste into PowerPoint.",
        "fields": [],
    },
    "jpg-to-pdf": {
        "title": "JPG to PDF",
        "category": "Convert PDF",
        "description": "Convert one or more JPG images into a single PDF.",
        "fields": [],
        "accept": "image/jpeg,.jpg,.jpeg",
        "multiple": True,
    },
    "png-to-pdf": {
        "title": "PNG to PDF",
        "category": "Convert PDF",
        "description": "Convert one or more PNG images into a single PDF.",
        "fields": [],
        "accept": "image/png,.png",
        "multiple": True,
    },
    "pdf-to-jpg": {
        "title": "PDF to JPG",
        "category": "Convert PDF",
        "description": "Export each PDF page as a JPG image inside a ZIP file.",
        "fields": [],
    },
    "pdf-to-png": {
        "title": "PDF to PNG",
        "category": "Convert PDF",
        "description": "Export each PDF page as a PNG image inside a ZIP file.",
        "fields": [],
    },
    "pdf-to-txt": {
        "title": "PDF to TXT",
        "category": "Convert PDF",
        "description": "Extract selectable text from a PDF into a plain text file.",
        "fields": [],
    },
    "txt-to-pdf": {
        "title": "TXT to PDF",
        "category": "Convert PDF",
        "description": "Convert plain text into a simple PDF document.",
        "fields": [{"name": "html", "label": "Text content", "placeholder": "Paste your text here", "required": True, "textarea": True}],
        "needs_file": False,
    },
}


@router.get("/edit-pdf")
async def editor_page(request: Request):
    seo = tool_page_seo(request, "edit-pdf")
    return templates.TemplateResponse(
        request,
        "editor.html",
        seo,
    )


@router.post("/edit-pdf", dependencies=[Depends(rate_limited(merge_rate_limiter))])
async def edit_pdf(files: List[UploadFile] = File(...), operations: str = Form("[]")):
    job_dir = create_job_dir()
    try:
        input_path = await save_valid_pdf(files[0], job_dir, 1)
        output_path = job_dir / "edited.pdf"
        apply_editor_operations(input_path, output_path, operations)
        return _download(output_path, "edited.pdf", "application/pdf", job_dir)
    except (UploadValidationError, ValueError) as exc:
        remove_job_dir(job_dir)
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc
    except Exception as exc:
        remove_job_dir(job_dir)
        raise HTTPException(status_code=400, detail="Could not edit this PDF.") from exc


async def _tool_page(request: Request, tool_slug: str):
    tool = TOOL_PAGES.get(tool_slug)
    if tool is None:
        raise HTTPException(status_code=404)
    seo = tool_page_seo(request, tool_slug)
    return templates.TemplateResponse(
        request,
        "tool_page.html",
        {
            **seo,
            "tool": tool,
            "tool_slug": tool_slug,
        },
    )


async def _process_tool(
    tool_slug: str,
    files: List[UploadFile] = File(default=[]),
    ranges: str = Form(""),
    degrees: str = Form("90"),
    position: str = Form("bottom-center"),
    text: str = Form(""),
    password: str = Form(""),
    signature: str = Form(""),
    html: str = Form(""),
):
    tool = TOOL_PAGES.get(tool_slug)
    if tool is None:
        raise HTTPException(status_code=404)

    job_dir = create_job_dir()
    try:
        output_path, filename, media_type = await _run_tool(
            tool_slug,
            tool,
            job_dir,
            files,
            {
                "ranges": ranges,
                "degrees": degrees,
                "position": position,
                "text": text,
                "password": password,
                "signature": signature,
                "html": html,
            },
        )
        return _download(output_path, filename, media_type, job_dir)
    except (UploadValidationError, ValueError, subprocess.CalledProcessError) as exc:
        remove_job_dir(job_dir)
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc
    except Exception as exc:
        remove_job_dir(job_dir)
        raise HTTPException(status_code=400, detail="Could not process this file.") from exc


async def _run_tool(
    tool_slug: str,
    tool: dict,
    job_dir: Path,
    files: List[UploadFile],
    form: dict,
) -> tuple[Path, str, str]:
    if not tool.get("needs_file", True):
        input_pdf = None
    elif tool_slug in {
        "images-to-pdf",
        "office-to-pdf",
        "word-to-pdf",
        "excel-to-pdf",
        "ppt-to-pdf",
        "jpg-to-pdf",
        "png-to-pdf",
    }:
        input_pdf = None
    else:
        min_files = int(tool.get("min_files", 1))
        max_files = int(tool.get("max_files", 1))
        if len(files) < min_files or len(files) > max_files:
            raise ValueError(f"Upload {min_files if min_files == max_files else f'{min_files}-{max_files}'} file(s).")
        input_pdf = await save_valid_pdf(files[0], job_dir, 1)

    if tool_slug == "split-pdf":
        output = job_dir / "split-pages.zip"
        split_pdf(input_pdf, form["ranges"], output)
        return output, "split-pages.zip", "application/zip"
    if tool_slug == "rotate-pdf":
        output = job_dir / "rotated.pdf"
        rotate_pdf(input_pdf, int(form["degrees"]), output, form["ranges"])
        return output, "rotated.pdf", "application/pdf"
    if tool_slug == "extract-pages":
        output = job_dir / "extracted-pages.pdf"
        extract_pages(input_pdf, form["ranges"], output)
        return output, "extracted-pages.pdf", "application/pdf"
    if tool_slug == "remove-pages":
        output = job_dir / "pages-removed.pdf"
        remove_pages(input_pdf, form["ranges"], output)
        return output, "pages-removed.pdf", "application/pdf"
    if tool_slug == "reorder-pages":
        output = job_dir / "reordered.pdf"
        reorder_pages(input_pdf, form["ranges"], output)
        return output, "reordered.pdf", "application/pdf"
    if tool_slug == "crop-pdf":
        output = job_dir / "cropped.pdf"
        margin = form["degrees"] or "36"
        crop_pdf(input_pdf, output, float(margin))
        return output, "cropped.pdf", "application/pdf"
    if tool_slug == "page-numbers":
        output = job_dir / "numbered.pdf"
        add_page_numbers(input_pdf, output, form["position"] or "bottom-center")
        return output, "numbered.pdf", "application/pdf"
    if tool_slug == "watermark-pdf":
        output = job_dir / "watermarked.pdf"
        add_text_watermark(input_pdf, output, form["text"])
        return output, "watermarked.pdf", "application/pdf"
    if tool_slug == "remove-watermark":
        output = job_dir / "watermark-removed.pdf"
        remove_watermark_text(input_pdf, output, form["text"])
        return output, "watermark-removed.pdf", "application/pdf"
    if tool_slug == "compress-pdf":
        output = job_dir / "compressed.pdf"
        compress_pdf(input_pdf, output)
        return output, "compressed.pdf", "application/pdf"
    if tool_slug == "repair-pdf":
        output = job_dir / "repaired.pdf"
        repair_pdf(input_pdf, output)
        return output, "repaired.pdf", "application/pdf"
    if tool_slug in {"images-to-pdf", "jpg-to-pdf", "png-to-pdf"}:
        allowed = {"png", "jpg", "jpeg"}
        if tool_slug == "jpg-to-pdf":
            allowed = {"jpg", "jpeg"}
        elif tool_slug == "png-to-pdf":
            allowed = {"png"}
        image_paths = [await _save_upload(upload, job_dir, allowed, index) for index, upload in enumerate(files, start=1)]
        output = job_dir / "images.pdf"
        images_to_pdf(image_paths, output)
        return output, "images.pdf", "application/pdf"
    if tool_slug == "pdf-to-images":
        output = job_dir / "pdf-images.zip"
        pdf_to_images(input_pdf, output, "png")
        return output, "pdf-images.zip", "application/zip"
    if tool_slug == "pdf-to-jpg":
        output = job_dir / "pdf-jpg.zip"
        pdf_to_images(input_pdf, output, "jpg")
        return output, "pdf-jpg.zip", "application/zip"
    if tool_slug == "pdf-to-png":
        output = job_dir / "pdf-png.zip"
        pdf_to_images(input_pdf, output, "png")
        return output, "pdf-png.zip", "application/zip"
    if tool_slug == "html-to-pdf":
        output = job_dir / "html.pdf"
        html_to_pdf(form["html"], output)
        return output, "html.pdf", "application/pdf"
    if tool_slug == "txt-to-pdf":
        output = job_dir / "text.pdf"
        txt_to_pdf(form["html"], output)
        return output, "text.pdf", "application/pdf"
    if tool_slug in {"office-to-pdf", "word-to-pdf", "excel-to-pdf", "ppt-to-pdf"}:
        extensions = {
            "office-to-pdf": {"doc", "docx", "xls", "xlsx", "ppt", "pptx"},
            "word-to-pdf": {"doc", "docx"},
            "excel-to-pdf": {"xls", "xlsx"},
            "ppt-to-pdf": {"ppt", "pptx"},
        }[tool_slug]
        office_path = await _save_upload(files[0], job_dir, extensions, 1)
        output = office_to_pdf(office_path, job_dir)
        return output, output.name, "application/pdf"
    if tool_slug in {"pdf-to-office", "pdf-to-word"}:
        output = job_dir / "pdf-text.docx"
        pdf_to_docx(input_pdf, output)
        return output, "pdf-text.docx", "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    if tool_slug == "pdf-to-excel":
        output = job_dir / "pdf-text.csv"
        pdf_to_csv(input_pdf, output)
        return output, "pdf-text.csv", "text/csv"
    if tool_slug == "pdf-to-ppt":
        output = job_dir / "pdf-outline.txt"
        pdf_to_outline_txt(input_pdf, output)
        return output, "pdf-outline.txt", "text/plain"
    if tool_slug == "pdf-to-txt":
        output = job_dir / "pdf-text.txt"
        pdf_to_txt(input_pdf, output)
        return output, "pdf-text.txt", "text/plain"
    if tool_slug == "protect-pdf":
        output = job_dir / "protected.pdf"
        protect_pdf(input_pdf, output, form["password"])
        return output, "protected.pdf", "application/pdf"
    if tool_slug == "unlock-pdf":
        output = job_dir / "unlocked.pdf"
        unlock_pdf(input_pdf, output, form["password"])
        return output, "unlocked.pdf", "application/pdf"
    if tool_slug == "sign-pdf":
        output = job_dir / "signed.pdf"
        sign_pdf(input_pdf, output, form["signature"])
        return output, "signed.pdf", "application/pdf"
    if tool_slug == "ocr-pdf":
        output = job_dir / "ocr.pdf"
        ocr_pdf(input_pdf, output)
        return output, "ocr.pdf", "application/pdf"
    if tool_slug == "redact-pdf":
        output = job_dir / "redacted.pdf"
        redact_pdf(input_pdf, output, form["text"])
        return output, "redacted.pdf", "application/pdf"
    if tool_slug == "compare-pdf":
        first = await save_valid_pdf(files[0], job_dir, 1)
        second = await save_valid_pdf(files[1], job_dir, 2)
        output = job_dir / "comparison.zip"
        compare_pdfs(first, second, output)
        return output, "comparison.zip", "application/zip"

    raise ValueError("Unsupported tool.")


async def _save_upload(upload: UploadFile, job_dir: Path, allowed_extensions: set[str], index: int) -> Path:
    filename = upload.filename or "upload"
    suffix = Path(filename).suffix.lower().lstrip(".")
    if suffix not in allowed_extensions:
        raise ValueError(f"{filename} must be one of: {', '.join(sorted(allowed_extensions))}.")

    if upload.size is not None and upload.size > MAX_UPLOAD_BYTES:
        await upload.close()
        raise ValueError(f"{filename} is larger than the 50 MB limit.")

    data = await upload.read(MAX_UPLOAD_BYTES + 1)
    await upload.close()
    if len(data) > MAX_UPLOAD_BYTES:
        raise ValueError(f"{filename} is larger than the 50 MB limit.")
    if not data:
        raise ValueError(f"{filename} is empty.")
    target = job_dir / f"{index:03d}-{secrets.token_hex(12)}.{suffix}"
    target.write_bytes(data)
    return target


def _download(path: Path, filename: str, media_type: str, job_dir: Path) -> FileResponse:
    return FileResponse(
        path=path,
        filename=filename,
        media_type=media_type,
        background=BackgroundTask(remove_job_dir, job_dir),
    )


def _make_tool_page(tool_slug: str) -> Callable:
    async def endpoint(request: Request):
        return await _tool_page(request, tool_slug)

    return endpoint


def _make_process_tool(tool_slug: str) -> Callable:
    async def endpoint(
        files: List[UploadFile] = File(default=[]),
        ranges: str = Form(""),
        degrees: str = Form("90"),
        position: str = Form("bottom-center"),
        text: str = Form(""),
        password: str = Form(""),
        signature: str = Form(""),
        html: str = Form(""),
    ):
        return await _process_tool(
            tool_slug,
            files,
            ranges,
            degrees,
            position,
            text,
            password,
            signature,
            html,
        )

    return endpoint


for _slug in TOOL_PAGES:
    router.add_api_route(
        f"/{_slug}",
        _make_tool_page(_slug),
        methods=["GET"],
        name=f"{_slug}-page",
    )
    router.add_api_route(
        f"/{_slug}",
        _make_process_tool(_slug),
        methods=["POST"],
        dependencies=[Depends(rate_limited(merge_rate_limiter))],
        name=f"{_slug}-process",
    )

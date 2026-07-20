from __future__ import annotations

from io import BytesIO
from zipfile import ZipFile

from fastapi.testclient import TestClient
from pypdf import PdfReader
from reportlab.pdfgen import canvas

from app.main import app
from app.services.pdf import _fitz_base_font


client = TestClient(app)


def sample_pdf(page_count: int = 3, label: str = "Sample") -> bytes:
    buffer = BytesIO()
    pdf = canvas.Canvas(buffer)
    for page in range(1, page_count + 1):
        pdf.drawString(72, 720, f"{label} page {page}")
        pdf.showPage()
    pdf.save()
    return buffer.getvalue()


def post_pdf(path: str, pdf: bytes, extra: dict | None = None):
    return client.post(
        path,
        data=extra or {},
        files=[("files", ("sample.pdf", pdf, "application/pdf"))],
    )


def test_all_tool_pages_load():
    paths = [
        "/split-pdf",
        "/rotate-pdf",
        "/extract-pages",
        "/remove-pages",
        "/page-numbers",
        "/watermark-pdf",
        "/compress-pdf",
        "/repair-pdf",
        "/pdf-to-images",
        "/html-to-pdf",
        "/pdf-to-office",
        "/protect-pdf",
        "/unlock-pdf",
        "/sign-pdf",
        "/redact-pdf",
        "/compare-pdf",
        "/edit-pdf",
        "/about",
    ]

    for path in paths:
        response = client.get(path)
        assert response.status_code == 200, path


def test_extract_rotate_remove_and_number_tools():
    pdf = sample_pdf(3)

    extracted = post_pdf("/extract-pages", pdf, {"ranges": "1,3"})
    assert extracted.status_code == 200
    assert len(PdfReader(BytesIO(extracted.content)).pages) == 2

    rotated = post_pdf("/rotate-pdf", pdf, {"degrees": "90", "ranges": "2"})
    assert rotated.status_code == 200
    assert len(PdfReader(BytesIO(rotated.content)).pages) == 3

    removed = post_pdf("/remove-pages", pdf, {"ranges": "2"})
    assert removed.status_code == 200
    assert len(PdfReader(BytesIO(removed.content)).pages) == 2

    numbered = post_pdf("/page-numbers", pdf, {"position": "bottom-center"})
    assert numbered.status_code == 200
    assert len(PdfReader(BytesIO(numbered.content)).pages) == 3


def test_split_pdf_returns_zip():
    response = post_pdf("/split-pdf", sample_pdf(4), {"ranges": "1-2,3-4"})

    assert response.status_code == 200
    archive = ZipFile(BytesIO(response.content))
    assert sorted(archive.namelist()) == ["split-1.pdf", "split-2.pdf"]


def test_editor_add_text_exports_pdf():
    response = client.post(
        "/edit-pdf",
        data={"operations": '[{"type":"add_text","page":1,"text":"Edited","x":72,"y":120}]'},
        files=[("files", ("sample.pdf", sample_pdf(1), "application/pdf"))],
    )

    assert response.status_code == 200
    assert len(PdfReader(BytesIO(response.content)).pages) == 1


def test_editor_font_mapping_preserves_bold():
    assert _fitz_base_font("Times-Bold") == "tibo"
    assert _fitz_base_font("Helvetica-Bold") == "hebo"
    assert _fitz_base_font("Courier-Bold") == "cobo"
    assert _fitz_base_font("Helvetica", force_bold=True) == "hebo"

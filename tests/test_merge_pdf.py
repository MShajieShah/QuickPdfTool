from io import BytesIO
import sys
from pathlib import Path

from fastapi.testclient import TestClient
from pypdf import PdfReader, PdfWriter

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from app.main import app
from app.seo.tool_content import TOOL_SEO
from app.services.pdf import reorder_pages, txt_to_pdf


client = TestClient(app)


def make_pdf(pages: int = 1) -> bytes:
    buffer = BytesIO()
    writer = PdfWriter()
    for _ in range(pages):
        writer.add_blank_page(width=72, height=72)
    writer.write(buffer)
    return buffer.getvalue()


def test_merge_pdf_endpoint_returns_combined_pdf():
    files = [
        ("files", ("one.pdf", make_pdf(), "application/pdf")),
        ("files", ("two.pdf", make_pdf(), "application/pdf")),
    ]

    response = client.post("/merge-pdf", files=files)

    assert response.status_code == 200
    assert response.headers["content-type"] == "application/pdf"

    merged = PdfReader(BytesIO(response.content))
    assert len(merged.pages) == 2


def test_homepage_and_sitemap_load():
    homepage = client.get("/")
    sitemap = client.get("/sitemap.xml")
    robots = client.get("/robots.txt")

    assert homepage.status_code == 200
    assert "Merge PDF" in homepage.text
    assert 'rel="canonical"' in homepage.text
    assert "application/ld+json" in homepage.text
    assert "PDF tools FAQ" in homepage.text
    assert sitemap.status_code == 200
    assert "/merge-pdf" in sitemap.text
    assert "/convert-pdf" in sitemap.text
    assert "/blog/how-to-merge-pdf" in sitemap.text
    assert "<lastmod>" in sitemap.text
    assert robots.status_code == 200
    assert "Sitemap:" in robots.text


def test_merge_page_has_seo_enrichment():
    page = client.get("/merge-pdf")
    assert page.status_code == 200
    assert 'rel="canonical"' in page.text
    assert "Related PDF tools" in page.text
    assert "How to use this tool" in page.text
    assert TOOL_SEO["merge-pdf"]["seo_title"] in page.text


def test_hubs_and_blog_pages_load():
    assert client.get("/organize-pdf").status_code == 200
    assert client.get("/convert-pdf").status_code == 200
    assert client.get("/blog").status_code == 200
    post = client.get("/blog/how-to-merge-pdf")
    assert post.status_code == 200
    assert "Merge PDF" in post.text


def test_new_convert_and_organize_tools_load():
    for path in (
        "/pdf-to-word",
        "/word-to-pdf",
        "/jpg-to-pdf",
        "/pdf-to-jpg",
        "/reorder-pages",
        "/crop-pdf",
        "/remove-watermark",
        "/txt-to-pdf",
    ):
        assert client.get(path).status_code == 200


def test_reorder_and_txt_helpers(tmp_path: Path):
    source = tmp_path / "source.pdf"
    source.write_bytes(make_pdf(3))
    output = tmp_path / "reordered.pdf"
    reorder_pages(source, "3,1,2", output)
    assert len(PdfReader(str(output)).pages) == 3

    text_pdf = tmp_path / "text.pdf"
    txt_to_pdf("Hello PDF tools", text_pdf)
    assert text_pdf.exists() and text_pdf.stat().st_size > 0

import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from fastapi.testclient import TestClient
from pypdf import PdfReader
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from app.main import app  # noqa: E402


def write_sample_pdf(path: Path, pages: int, label: str) -> None:
    pdf = canvas.Canvas(str(path))
    for page_number in range(1, pages + 1):
        pdf.drawString(72, 720, f"{label} page {page_number}")
        pdf.showPage()
    pdf.save()


def main() -> None:
    with TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        first = tmp_path / "first.pdf"
        second = tmp_path / "second.pdf"
        write_sample_pdf(first, 1, "First")
        write_sample_pdf(second, 2, "Second")

        with first.open("rb") as first_file, second.open("rb") as second_file:
            response = TestClient(app).post(
                "/merge-pdf",
                files=[
                    ("files", ("first.pdf", first_file, "application/pdf")),
                    ("files", ("second.pdf", second_file, "application/pdf")),
                ],
            )

        response.raise_for_status()
        output = tmp_path / "merged.pdf"
        output.write_bytes(response.content)

        page_count = len(PdfReader(str(output)).pages)
        if page_count != 3:
            raise AssertionError(f"Expected 3 merged pages, got {page_count}.")

    print("Merge smoke test passed: generated PDFs merged into a 3-page output.")


if __name__ == "__main__":
    main()

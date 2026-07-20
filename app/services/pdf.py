from __future__ import annotations

import io
import json
import shutil
import subprocess
import zipfile
from pathlib import Path
from typing import Any, Iterable, List

from pypdf import PdfReader, PdfWriter
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas


def merge_pdfs(input_paths: List[Path], output_path: Path) -> int:
    writer = PdfWriter()
    page_count = 0

    for input_path in input_paths:
        reader = PdfReader(str(input_path))
        if reader.is_encrypted:
            raise ValueError("Encrypted PDFs are not supported yet.")
        for page in reader.pages:
            writer.add_page(page)
            page_count += 1

    if page_count == 0:
        raise ValueError("No PDF pages were found to merge.")

    with output_path.open("wb") as output:
        writer.write(output)

    return page_count


def parse_page_ranges(range_text: str, total_pages: int) -> List[int]:
    pages: List[int] = []
    for part in (range_text or "").replace(" ", "").split(","):
        if not part:
            continue
        if "-" in part:
            start_text, end_text = part.split("-", 1)
            start = int(start_text)
            end = int(end_text)
            if start > end:
                raise ValueError("Page range start cannot be greater than end.")
            pages.extend(range(start, end + 1))
        else:
            pages.append(int(part))

    if not pages:
        raise ValueError("Enter at least one page or page range.")

    unique_pages: List[int] = []
    for page in pages:
        if page < 1 or page > total_pages:
            raise ValueError(f"Page {page} is outside the document range.")
        if page not in unique_pages:
            unique_pages.append(page)
    return unique_pages


def _write_pages(reader: PdfReader, page_numbers: Iterable[int], output_path: Path) -> int:
    writer = PdfWriter()
    count = 0
    for page_number in page_numbers:
        writer.add_page(reader.pages[page_number - 1])
        count += 1
    if count == 0:
        raise ValueError("No pages were selected.")
    with output_path.open("wb") as output:
        writer.write(output)
    return count


def split_pdf(input_path: Path, range_text: str, output_zip: Path) -> int:
    reader = PdfReader(str(input_path))
    if reader.is_encrypted:
        raise ValueError("Encrypted PDFs are not supported.")

    ranges = [part.strip() for part in range_text.split(",") if part.strip()]
    if not ranges:
        raise ValueError("Enter ranges like 1-2,3-4.")

    created = 0
    with zipfile.ZipFile(output_zip, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for index, range_part in enumerate(ranges, start=1):
            pages = parse_page_ranges(range_part, len(reader.pages))
            buffer = io.BytesIO()
            writer = PdfWriter()
            for page_number in pages:
                writer.add_page(reader.pages[page_number - 1])
            writer.write(buffer)
            archive.writestr(f"split-{index}.pdf", buffer.getvalue())
            created += 1
    return created


def extract_pages(input_path: Path, range_text: str, output_path: Path) -> int:
    reader = PdfReader(str(input_path))
    if reader.is_encrypted:
        raise ValueError("Encrypted PDFs are not supported.")
    pages = parse_page_ranges(range_text, len(reader.pages))
    return _write_pages(reader, pages, output_path)


def remove_pages(input_path: Path, range_text: str, output_path: Path) -> int:
    reader = PdfReader(str(input_path))
    if reader.is_encrypted:
        raise ValueError("Encrypted PDFs are not supported.")
    remove = set(parse_page_ranges(range_text, len(reader.pages)))
    keep = [page for page in range(1, len(reader.pages) + 1) if page not in remove]
    return _write_pages(reader, keep, output_path)


def rotate_pdf(input_path: Path, degrees: int, output_path: Path, range_text: str = "") -> int:
    if degrees not in {90, 180, 270}:
        raise ValueError("Rotation must be 90, 180, or 270 degrees.")

    reader = PdfReader(str(input_path))
    if reader.is_encrypted:
        raise ValueError("Encrypted PDFs are not supported.")

    selected = set(parse_page_ranges(range_text, len(reader.pages))) if range_text else set(range(1, len(reader.pages) + 1))
    writer = PdfWriter()
    for index, page in enumerate(reader.pages, start=1):
        if index in selected:
            page.rotate(degrees)
        writer.add_page(page)
    with output_path.open("wb") as output:
        writer.write(output)
    return len(selected)


def _overlay_for_page(width: float, height: float, draw_fn) -> PdfReader:
    buffer = io.BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=(width, height))
    draw_fn(pdf, width, height)
    pdf.save()
    buffer.seek(0)
    return PdfReader(buffer)


def add_page_numbers(input_path: Path, output_path: Path, position: str = "bottom-center") -> int:
    reader = PdfReader(str(input_path))
    writer = PdfWriter()
    total = len(reader.pages)

    for index, page in enumerate(reader.pages, start=1):
        width = float(page.mediabox.width)
        height = float(page.mediabox.height)

        def draw(pdf_canvas, page_width, page_height, page_index=index):
            pdf_canvas.setFillColor(colors.HexColor("#222222"))
            pdf_canvas.setFont("Helvetica", 10)
            text = f"{page_index} / {total}"
            if position == "bottom-left":
                x, y, align = 36, 28, "left"
            elif position == "bottom-right":
                x, y, align = page_width - 36, 28, "right"
            else:
                x, y, align = page_width / 2, 28, "center"
            if align == "center":
                pdf_canvas.drawCentredString(x, y, text)
            elif align == "right":
                pdf_canvas.drawRightString(x, y, text)
            else:
                pdf_canvas.drawString(x, y, text)

        overlay_page = _overlay_for_page(width, height, draw).pages[0]
        page.merge_page(overlay_page)
        writer.add_page(page)

    with output_path.open("wb") as output:
        writer.write(output)
    return total


def add_text_watermark(input_path: Path, output_path: Path, text: str) -> int:
    if not text.strip():
        raise ValueError("Watermark text is required.")

    reader = PdfReader(str(input_path))
    writer = PdfWriter()
    for page in reader.pages:
        width = float(page.mediabox.width)
        height = float(page.mediabox.height)

        def draw(pdf_canvas, page_width, page_height):
            pdf_canvas.saveState()
            pdf_canvas.translate(page_width / 2, page_height / 2)
            pdf_canvas.rotate(35)
            pdf_canvas.setFillColor(colors.Color(1, 0.25, 0.12, alpha=0.18))
            pdf_canvas.setFont("Helvetica-Bold", max(28, min(page_width, page_height) / 9))
            pdf_canvas.drawCentredString(0, 0, text)
            pdf_canvas.restoreState()

        overlay_page = _overlay_for_page(width, height, draw).pages[0]
        page.merge_page(overlay_page)
        writer.add_page(page)

    with output_path.open("wb") as output:
        writer.write(output)
    return len(reader.pages)


def repair_pdf(input_path: Path, output_path: Path) -> int:
    reader = PdfReader(str(input_path), strict=False)
    writer = PdfWriter()
    for page in reader.pages:
        writer.add_page(page)
    with output_path.open("wb") as output:
        writer.write(output)
    return len(reader.pages)


def protect_pdf(input_path: Path, output_path: Path, password: str) -> int:
    if not password:
        raise ValueError("Password is required.")
    reader = PdfReader(str(input_path))
    writer = PdfWriter()
    for page in reader.pages:
        writer.add_page(page)
    writer.encrypt(password)
    with output_path.open("wb") as output:
        writer.write(output)
    return len(reader.pages)


def unlock_pdf(input_path: Path, output_path: Path, password: str) -> int:
    reader = PdfReader(str(input_path))
    if reader.is_encrypted and reader.decrypt(password or "") == 0:
        raise ValueError("Could not unlock PDF with that password.")
    writer = PdfWriter()
    for page in reader.pages:
        writer.add_page(page)
    with output_path.open("wb") as output:
        writer.write(output)
    return len(reader.pages)


def compress_pdf(input_path: Path, output_path: Path) -> None:
    gs = shutil.which("gs")
    if not gs:
        repair_pdf(input_path, output_path)
        return
    command = [
        gs,
        "-sDEVICE=pdfwrite",
        "-dCompatibilityLevel=1.4",
        "-dPDFSETTINGS=/ebook",
        "-dNOPAUSE",
        "-dQUIET",
        "-dBATCH",
        f"-sOutputFile={output_path}",
        str(input_path),
    ]
    subprocess.run(command, check=True)


def images_to_pdf(image_paths: List[Path], output_path: Path) -> int:
    import img2pdf

    if not image_paths:
        raise ValueError("Upload at least one image.")
    output_path.write_bytes(img2pdf.convert([str(path) for path in image_paths]))
    return len(image_paths)


def pdf_to_images(input_path: Path, output_zip: Path, image_format: str = "png") -> int:
    import fitz

    fmt = (image_format or "png").lower()
    if fmt not in {"png", "jpg", "jpeg"}:
        raise ValueError("Image format must be png or jpg.")
    export_format = "jpeg" if fmt in {"jpg", "jpeg"} else "png"
    extension = "jpg" if export_format == "jpeg" else "png"

    doc = fitz.open(input_path)
    with zipfile.ZipFile(output_zip, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for index, page in enumerate(doc, start=1):
            pixmap = page.get_pixmap(matrix=fitz.Matrix(2, 2), alpha=False)
            archive.writestr(f"page-{index}.{extension}", pixmap.tobytes(export_format))
    count = doc.page_count
    doc.close()
    return count


def reorder_pages(input_path: Path, order_text: str, output_path: Path) -> int:
    reader = PdfReader(str(input_path))
    if reader.is_encrypted:
        raise ValueError("Encrypted PDFs are not supported.")
    pages = parse_page_ranges(order_text, len(reader.pages))
    return _write_pages(reader, pages, output_path)


def crop_pdf(input_path: Path, output_path: Path, margin: float = 36.0) -> int:
    import fitz

    try:
        margin_value = float(margin)
    except (TypeError, ValueError) as exc:
        raise ValueError("Margin must be a number of points.") from exc
    if margin_value < 0:
        raise ValueError("Margin cannot be negative.")

    doc = fitz.open(input_path)
    for page in doc:
        rect = page.rect
        if rect.width <= margin_value * 2 or rect.height <= margin_value * 2:
            raise ValueError("Crop margin is too large for one or more pages.")
        page.set_cropbox(
            fitz.Rect(
                rect.x0 + margin_value,
                rect.y0 + margin_value,
                rect.x1 - margin_value,
                rect.y1 - margin_value,
            )
        )
    count = doc.page_count
    doc.save(output_path)
    doc.close()
    return count


def remove_watermark_text(input_path: Path, output_path: Path, text: str) -> int:
    return redact_pdf(input_path, output_path, text)


def pdf_to_txt(input_path: Path, output_path: Path) -> int:
    import fitz

    doc = fitz.open(input_path)
    chunks: List[str] = []
    for index, page in enumerate(doc, start=1):
        chunks.append(f"--- Page {index} ---")
        chunks.append(page.get_text("text") or "")
        chunks.append("")
    count = doc.page_count
    doc.close()
    output_path.write_text("\n".join(chunks), encoding="utf-8")
    return count


def txt_to_pdf(text: str, output_path: Path) -> None:
    if not text.strip():
        raise ValueError("Text content is required.")
    buffer = io.BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=letter)
    width, height = letter
    cursor_y = height - 48
    pdf.setFont("Helvetica", 11)
    for raw_line in text.splitlines() or [""]:
        line = raw_line[:110]
        if cursor_y < 48:
            pdf.showPage()
            pdf.setFont("Helvetica", 11)
            cursor_y = height - 48
        pdf.drawString(48, cursor_y, line)
        cursor_y -= 14
    pdf.save()
    output_path.write_bytes(buffer.getvalue())


def pdf_to_csv(input_path: Path, output_path: Path) -> int:
    import csv
    import fitz

    doc = fitz.open(input_path)
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["page", "text"])
        for index, page in enumerate(doc, start=1):
            writer.writerow([index, (page.get_text("text") or "").strip()])
    count = doc.page_count
    doc.close()
    return count


def pdf_to_outline_txt(input_path: Path, output_path: Path) -> int:
    return pdf_to_txt(input_path, output_path)


def html_to_pdf(html: str, output_path: Path) -> None:
    if not html.strip():
        raise ValueError("HTML content is required.")
    try:
        from weasyprint import HTML
    except Exception:
        buffer = io.BytesIO()
        pdf = canvas.Canvas(buffer, pagesize=letter)
        text = pdf.beginText(48, 740)
        text.setFont("Helvetica", 11)
        for line in html.replace("<br>", "\n").splitlines()[:55]:
            text.textLine(line[:100])
        pdf.drawText(text)
        pdf.save()
        output_path.write_bytes(buffer.getvalue())
        return
    HTML(string=html).write_pdf(str(output_path))


def office_to_pdf(input_path: Path, output_dir: Path) -> Path:
    libreoffice = shutil.which("libreoffice") or shutil.which("soffice")
    if not libreoffice:
        raise ValueError("LibreOffice is not installed in this environment.")
    subprocess.run(
        [
            libreoffice,
            "--headless",
            "--convert-to",
            "pdf",
            "--outdir",
            str(output_dir),
            str(input_path),
        ],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    output_path = output_dir / f"{input_path.stem}.pdf"
    if not output_path.exists():
        raise ValueError("LibreOffice did not create a PDF output.")
    return output_path


def pdf_to_docx(input_path: Path, output_path: Path) -> int:
    import fitz
    from docx import Document

    doc = fitz.open(input_path)
    document = Document()
    for index, page in enumerate(doc, start=1):
        if index > 1:
            document.add_page_break()
        document.add_heading(f"Page {index}", level=2)
        document.add_paragraph(page.get_text("text") or "")
    count = doc.page_count
    doc.close()
    document.save(output_path)
    return count


def sign_pdf(input_path: Path, output_path: Path, signature: str) -> int:
    if not signature.strip():
        raise ValueError("Signature text is required.")
    reader = PdfReader(str(input_path))
    writer = PdfWriter()
    for index, page in enumerate(reader.pages, start=1):
        width = float(page.mediabox.width)
        height = float(page.mediabox.height)

        def draw(pdf_canvas, page_width, page_height):
            pdf_canvas.setStrokeColor(colors.HexColor("#ff5c35"))
            pdf_canvas.setFillColor(colors.HexColor("#201a2d"))
            pdf_canvas.roundRect(page_width - 220, 36, 170, 54, 8, stroke=1, fill=0)
            pdf_canvas.setFont("Helvetica-Oblique", 15)
            pdf_canvas.drawString(page_width - 205, 62, signature)
            pdf_canvas.setFont("Helvetica", 8)
            pdf_canvas.drawString(page_width - 205, 48, "Digitally placed signature")

        overlay_page = _overlay_for_page(width, height, draw).pages[0]
        page.merge_page(overlay_page)
        writer.add_page(page)
    with output_path.open("wb") as output:
        writer.write(output)
    return len(reader.pages)


def ocr_pdf(input_path: Path, output_path: Path) -> None:
    ocrmypdf = shutil.which("ocrmypdf")
    if not ocrmypdf:
        raise ValueError("OCRmyPDF is not installed in this environment.")
    subprocess.run([ocrmypdf, "--skip-text", str(input_path), str(output_path)], check=True)


def redact_pdf(input_path: Path, output_path: Path, search_text: str) -> int:
    import fitz

    if not search_text.strip():
        raise ValueError("Text to redact is required.")
    doc = fitz.open(input_path)
    matches = 0
    for page in doc:
        for rect in page.search_for(search_text):
            page.add_redact_annot(rect, fill=(0, 0, 0))
            matches += 1
        page.apply_redactions()
    doc.save(output_path)
    doc.close()
    return matches


def compare_pdfs(first_path: Path, second_path: Path, output_zip: Path) -> int:
    import fitz

    first = fitz.open(first_path)
    second = fitz.open(second_path)
    page_count = max(first.page_count, second.page_count)
    with zipfile.ZipFile(output_zip, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        summary = [f"First PDF pages: {first.page_count}", f"Second PDF pages: {second.page_count}"]
        for index in range(page_count):
            if index >= first.page_count or index >= second.page_count:
                summary.append(f"Page {index + 1}: page exists in only one file")
                continue
            first_text = first[index].get_text("text")
            second_text = second[index].get_text("text")
            if first_text != second_text:
                summary.append(f"Page {index + 1}: text differs")
        archive.writestr("comparison-summary.txt", "\n".join(summary))
    first.close()
    second.close()
    return page_count


def apply_editor_operations(input_path: Path, output_path: Path, operations_json: str) -> int:
    operations: List[dict[str, Any]] = json.loads(operations_json or "[]")
    try:
        import fitz
    except ModuleNotFoundError:
        return _apply_editor_operations_with_pypdf(input_path, output_path, operations)

    doc = fitz.open(input_path)
    deleted_pages = sorted(
        {int(op.get("page", 0)) - 1 for op in operations if op.get("type") == "delete_page"},
        reverse=True,
    )
    for page_index in deleted_pages:
        if 0 <= page_index < doc.page_count:
            doc.delete_page(page_index)

    for op in operations:
        op_type = op.get("type")
        page_number = int(op.get("page", 1)) - 1
        if page_number < 0 or page_number >= doc.page_count:
            continue
        page = doc[page_number]

        if op_type == "rotate_page":
            page.set_rotation((page.rotation + int(op.get("degrees", 90))) % 360)
        elif op_type == "add_text":
            font_name = "hebo" if op.get("bold") else "helv"
            page.insert_text(
                fitz.Point(float(op.get("x", 72)), float(op.get("y", 72))),
                str(op.get("text", "")),
                fontsize=float(op.get("size", 14)),
                fontname=font_name,
                color=(0.1, 0.1, 0.1),
            )
        elif op_type == "replace_text":
            search = str(op.get("search", ""))
            replacement = str(op.get("replacement", ""))
            if not search:
                continue
            replacements = []
            for rect in page.search_for(search):
                replacements.append((rect, _text_style_for_rect(page, rect, op)))
                page.add_redact_annot(rect, fill=(1, 1, 1))
            page.apply_redactions()
            for rect, style in replacements:
                _insert_replacement_text(page, rect, replacement, style)
        elif op_type == "redact_text":
            search = str(op.get("search", ""))
            if not search:
                continue
            for rect in page.search_for(search):
                page.add_redact_annot(rect, fill=(0, 0, 0))
            page.apply_redactions()

    doc.save(output_path)
    count = doc.page_count
    doc.close()
    return count


def _text_style_for_rect(page, rect, operation: dict[str, Any] | None = None) -> dict[str, Any]:
    operation = operation or {}
    default = {
        "size": float(operation.get("size") or max(8, rect.height * 0.72)),
        "font": "hebo" if operation.get("bold") else "helv",
        "color": (0, 0, 0),
    }
    try:
        text_dict = page.get_text("dict", clip=rect + (-2, -2, 2, 2))
    except Exception:
        return default

    for block in text_dict.get("blocks", []):
        for line in block.get("lines", []):
            for span in line.get("spans", []):
                size = float(span.get("size") or default["size"])
                color_value = int(span.get("color", 0))
                font = _fitz_base_font(span.get("font", ""), force_bold=bool(operation.get("bold")))
                color = (
                    ((color_value >> 16) & 255) / 255,
                    ((color_value >> 8) & 255) / 255,
                    (color_value & 255) / 255,
                )
                return {"size": size, "font": font, "color": color}
    return default


def _insert_replacement_text(page, rect, text: str, style: dict[str, Any]) -> None:
    # `insert_textbox` can skip drawing if the edited text does not fit the
    # original rectangle. Baseline insertion keeps edited text visible.
    size = float(style["size"])
    baseline_y = rect.y1 - max(1.0, rect.height * 0.18)
    page.insert_text(
        (rect.x0, baseline_y),
        text,
        fontsize=size,
        fontname=style["font"],
        color=style["color"],
    )


def _fitz_base_font(font_name: str, force_bold: bool = False) -> str:
    lowered = font_name.lower()
    is_bold = force_bold or "bold" in lowered or "black" in lowered or "heavy" in lowered
    is_italic = "italic" in lowered or "oblique" in lowered
    if "cour" in lowered:
        if is_bold and is_italic:
            return "cobo"
        return "cobo" if is_bold else "cour"
    if "times" in lowered or "roman" in lowered:
        if is_bold and is_italic:
            return "tibi"
        return "tibo" if is_bold else "tiro"
    if is_bold and is_italic:
        return "hebi"
    return "hebo" if is_bold else "helv"


def _apply_editor_operations_with_pypdf(input_path: Path, output_path: Path, operations: List[dict[str, Any]]) -> int:
    reader = PdfReader(str(input_path))
    writer = PdfWriter()
    deleted_pages = {int(op.get("page", 0)) for op in operations if op.get("type") == "delete_page"}

    for page_number, page in enumerate(reader.pages, start=1):
        if page_number in deleted_pages:
            continue

        for op in operations:
            if int(op.get("page", 1)) != page_number:
                continue
            op_type = op.get("type")
            if op_type == "rotate_page":
                page.rotate(int(op.get("degrees", 90)))
            elif op_type == "add_text":
                width = float(page.mediabox.width)
                height = float(page.mediabox.height)

                def draw(pdf_canvas, page_width, page_height, operation=op):
                    pdf_canvas.setFillColor(colors.HexColor("#201a2d"))
                    font_name = "Helvetica-Bold" if operation.get("bold") else "Helvetica"
                    pdf_canvas.setFont(font_name, float(operation.get("size", 14)))
                    pdf_canvas.drawString(
                        float(operation.get("x", 72)),
                        page_height - float(operation.get("y", 120)),
                        str(operation.get("text", "")),
                    )

                overlay_page = _overlay_for_page(width, height, draw).pages[0]
                page.merge_page(overlay_page)

        writer.add_page(page)

    if len(writer.pages) == 0:
        raise ValueError("The edited PDF would not contain any pages.")
    with output_path.open("wb") as output:
        writer.write(output)
    return len(writer.pages)

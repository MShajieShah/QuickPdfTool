from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ToolItem:
    title: str
    path: str
    description: str
    phase: str
    category: str
    icon: str
    is_live: bool = False


# Category display order matches iLovePDF homepage sections.
CATEGORY_ORDER = (
    "Organize PDF",
    "Optimize PDF",
    "Convert PDF",
    "Edit PDF",
    "PDF Security",
    "PDF Intelligence",
)

TOOLS: list[ToolItem] = [
    # Organize PDF
    ToolItem(
        "Merge PDF",
        "/merge-pdf",
        "Combine PDFs in the order you want with the easiest PDF merger available.",
        "Phase 1",
        "Organize PDF",
        "merge",
        True,
    ),
    ToolItem(
        "Split PDF",
        "/split-pdf",
        "Separate one page or a whole set into independent PDF files.",
        "Phase 1",
        "Organize PDF",
        "split",
        True,
    ),
    ToolItem(
        "Rotate PDF",
        "/rotate-pdf",
        "Rotate your PDFs the way you need them — all pages or selected ones.",
        "Phase 1",
        "Organize PDF",
        "rotate",
        True,
    ),
    ToolItem(
        "Extract Pages",
        "/extract-pages",
        "Create a new PDF from selected pages of your document.",
        "Phase 1",
        "Organize PDF",
        "extract",
        True,
    ),
    ToolItem(
        "Remove Pages",
        "/remove-pages",
        "Delete pages you no longer need from your PDF.",
        "Phase 1",
        "Organize PDF",
        "remove",
        True,
    ),
    ToolItem(
        "Reorder Pages",
        "/reorder-pages",
        "Rearrange PDF pages into any custom order.",
        "Phase 5",
        "Organize PDF",
        "extract",
        True,
    ),
    ToolItem(
        "Crop PDF",
        "/crop-pdf",
        "Crop margins from every PDF page for a tighter layout.",
        "Phase 5",
        "Organize PDF",
        "remove",
        True,
    ),
    # Optimize PDF
    ToolItem(
        "Compress PDF",
        "/compress-pdf",
        "Reduce file size while keeping good PDF quality.",
        "Phase 2",
        "Optimize PDF",
        "compress",
        True,
    ),
    ToolItem(
        "Repair PDF",
        "/repair-pdf",
        "Repair a damaged PDF and recover data where possible.",
        "Phase 2",
        "Optimize PDF",
        "repair",
        True,
    ),
    # Convert PDF
    ToolItem(
        "Images to PDF",
        "/images-to-pdf",
        "Convert JPG or PNG images to PDF in seconds.",
        "Phase 2",
        "Convert PDF",
        "img2pdf",
        True,
    ),
    ToolItem(
        "PDF to Images",
        "/pdf-to-images",
        "Convert each PDF page into an image file.",
        "Phase 2",
        "Convert PDF",
        "pdf2img",
        True,
    ),
    ToolItem(
        "HTML to PDF",
        "/html-to-pdf",
        "Convert webpages in HTML to PDF with a click.",
        "Phase 2",
        "Convert PDF",
        "html2pdf",
        True,
    ),
    ToolItem(
        "Office to PDF",
        "/office-to-pdf",
        "Convert Word, Excel, and PowerPoint files to PDF.",
        "Phase 3",
        "Convert PDF",
        "office2pdf",
        True,
    ),
    ToolItem(
        "PDF to Office",
        "/pdf-to-office",
        "Export PDFs to editable Word, Excel, or PowerPoint formats.",
        "Phase 3",
        "Convert PDF",
        "pdf2office",
        True,
    ),
    ToolItem("Word to PDF", "/word-to-pdf", "Convert Word DOC or DOCX files to PDF.", "Phase 5", "Convert PDF", "office2pdf", True),
    ToolItem("Excel to PDF", "/excel-to-pdf", "Convert Excel spreadsheets to PDF.", "Phase 5", "Convert PDF", "office2pdf", True),
    ToolItem("PPT to PDF", "/ppt-to-pdf", "Convert PowerPoint slideshows to PDF.", "Phase 5", "Convert PDF", "office2pdf", True),
    ToolItem("PDF to Word", "/pdf-to-word", "Export PDF text into an editable Word DOCX file.", "Phase 5", "Convert PDF", "pdf2office", True),
    ToolItem("PDF to Excel", "/pdf-to-excel", "Export PDF text into a CSV spreadsheet.", "Phase 5", "Convert PDF", "pdf2office", True),
    ToolItem("PDF to PPT", "/pdf-to-ppt", "Export PDF text as an editable outline file.", "Phase 5", "Convert PDF", "pdf2office", True),
    ToolItem("JPG to PDF", "/jpg-to-pdf", "Convert JPG images into a PDF document.", "Phase 5", "Convert PDF", "img2pdf", True),
    ToolItem("PNG to PDF", "/png-to-pdf", "Convert PNG images into a PDF document.", "Phase 5", "Convert PDF", "img2pdf", True),
    ToolItem("PDF to JPG", "/pdf-to-jpg", "Export PDF pages as JPG images in a ZIP.", "Phase 5", "Convert PDF", "pdf2img", True),
    ToolItem("PDF to PNG", "/pdf-to-png", "Export PDF pages as PNG images in a ZIP.", "Phase 5", "Convert PDF", "pdf2img", True),
    ToolItem("PDF to TXT", "/pdf-to-txt", "Extract text from a PDF into a plain text file.", "Phase 5", "Convert PDF", "pdf2office", True),
    ToolItem("TXT to PDF", "/txt-to-pdf", "Convert plain text into a simple PDF document.", "Phase 5", "Convert PDF", "html2pdf", True),
    # Edit PDF
    ToolItem(
        "Online PDF Editor",
        "/edit-pdf",
        "Add text, annotations, and edits to a PDF document in your browser.",
        "Phase 1",
        "Edit PDF",
        "edit",
        True,
    ),
    ToolItem(
        "Add Page Numbers",
        "/page-numbers",
        "Add page numbers into PDFs with ease. Choose position and style.",
        "Phase 1",
        "Edit PDF",
        "pagenumbers",
        True,
    ),
    ToolItem(
        "Watermark PDF",
        "/watermark-pdf",
        "Stamp an image or text over your PDF in seconds.",
        "Phase 1",
        "Edit PDF",
        "watermark",
        True,
    ),
    ToolItem(
        "Remove Watermark",
        "/remove-watermark",
        "Remove matching watermark text from PDF pages.",
        "Phase 5",
        "Edit PDF",
        "redact",
        True,
    ),
    # PDF Security
    ToolItem(
        "Protect PDF",
        "/protect-pdf",
        "Protect PDF files with a password to prevent unauthorized access.",
        "Phase 4",
        "PDF Security",
        "protect",
        True,
    ),
    ToolItem(
        "Unlock PDF",
        "/unlock-pdf",
        "Remove PDF password security when you have permission.",
        "Phase 4",
        "PDF Security",
        "unlock",
        True,
    ),
    ToolItem(
        "Sign PDF",
        "/sign-pdf",
        "Sign yourself by placing a visible signature on a PDF.",
        "Phase 4",
        "PDF Security",
        "sign",
        True,
    ),
    # PDF Intelligence
    ToolItem(
        "OCR PDF",
        "/ocr-pdf",
        "Easily convert scanned PDF into searchable and selectable documents.",
        "Phase 4",
        "PDF Intelligence",
        "ocr",
        True,
    ),
    ToolItem(
        "Redact PDF",
        "/redact-pdf",
        "Permanently remove sensitive text and graphics from a PDF.",
        "Phase 4",
        "PDF Intelligence",
        "redact",
        True,
    ),
    ToolItem(
        "Compare PDF",
        "/compare-pdf",
        "Show a side-by-side document comparison and spot changes.",
        "Phase 4",
        "PDF Intelligence",
        "compare",
        True,
    ),
]


CATEGORY_DESCRIPTIONS = {
    "Organize PDF": "Merge, split, rotate, extract, remove, reorder, and crop pages.",
    "Optimize PDF": "Compress and repair PDF files.",
    "Convert PDF": "Convert Word, Excel, PowerPoint, images, HTML, and text to and from PDF.",
    "Edit PDF": "Edit, number pages, watermark, and remove watermarks.",
    "PDF Security": "Protect, unlock, and sign your PDFs.",
    "PDF Intelligence": "OCR, redact, and compare documents.",
}


def tool_categories() -> list[dict]:
    grouped: dict[str, list[ToolItem]] = {}
    for tool in TOOLS:
        grouped.setdefault(tool.category, []).append(tool)

    categories: list[dict] = []
    for category in CATEGORY_ORDER:
        tools = grouped.get(category, [])
        if not tools:
            continue
        categories.append(
            {
                "name": category,
                "slug": category.lower().replace(" ", "-"),
                "description": CATEGORY_DESCRIPTIONS.get(category, ""),
                "tools": [
                    {
                        "name": tool.title,
                        "slug": tool.path.lstrip("/"),
                        "summary": tool.description,
                        "phase": tool.phase,
                        "icon": tool.icon,
                        "is_built": tool.is_live,
                    }
                    for tool in tools
                ],
            }
        )
    return categories


def tool_paths() -> list[str]:
    return [tool.path.lstrip("/") for tool in TOOLS]


def tool_by_slug(slug: str) -> ToolItem | None:
    normalized = slug if slug.startswith("/") else f"/{slug}"
    for tool in TOOLS:
        if tool.path == normalized or tool.path.lstrip("/") == slug:
            return tool
    return None


def category_anchor(category: str) -> str:
    return category.lower().replace(" ", "-")

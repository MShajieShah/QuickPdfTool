from __future__ import annotations

from typing import Any

from app.tools import tool_categories


HUBS: dict[str, dict[str, Any]] = {
    "organize-pdf": {
        "category": "Organize PDF",
        "seo_title": "Organize PDF Tools — Merge, Split, Rotate & More",
        "seo_description": "Organize PDF tools to merge, split, rotate, extract, remove, reorder, and crop PDF pages online for free.",
        "h1": "Organize PDF tools",
        "intro": "Rearrange and clean up document structure with merge, split, rotate, extract, remove, reorder, and crop tools.",
    },
    "convert-pdf": {
        "category": "Convert PDF",
        "seo_title": "Convert PDF Tools — Word, Excel, JPG, PNG & More",
        "seo_description": "Convert PDF tools for Word, Excel, PowerPoint, JPG, PNG, HTML, and TXT. Free online PDF converters.",
        "h1": "Convert PDF tools",
        "intro": "Move documents between PDF and Word, Excel, PowerPoint, images, HTML, and plain text.",
    },
    "optimize-pdf": {
        "category": "Optimize PDF",
        "seo_title": "Compress & Optimize PDF Tools Online",
        "seo_description": "Compress and repair PDF files online. Reduce file size and fix damaged documents with free optimize tools.",
        "h1": "Compress and optimize PDF tools",
        "intro": "Shrink large attachments and repair damaged files before sharing or archiving.",
    },
    "edit-pdf-tools": {
        "category": "Edit PDF",
        "seo_title": "Edit PDF Tools — Editor, Numbers, Watermark",
        "seo_description": "Edit PDF tools for online editing, page numbers, watermarks, and watermark removal.",
        "h1": "Edit PDF tools",
        "intro": "Make quick document changes with the online editor, page numbers, watermarks, and watermark cleanup.",
    },
    "pdf-security": {
        "category": "PDF Security",
        "seo_title": "PDF Security Tools — Protect, Unlock & Sign",
        "seo_description": "Secure PDF tools to password-protect, unlock, sign, and control access to your documents online.",
        "h1": "PDF security tools",
        "intro": "Protect sensitive files, unlock documents you own, and add visible signature text for approvals.",
    },
    "ocr-tools": {
        "category": "PDF Intelligence",
        "seo_title": "OCR & PDF Intelligence Tools Online",
        "seo_description": "OCR PDF, redact sensitive text, and compare document versions with free PDF intelligence tools.",
        "h1": "OCR and PDF intelligence tools",
        "intro": "Make scans searchable, permanently remove sensitive text, and compare document versions.",
    },
}

# Map category name -> hub slug for nav/footer links
CATEGORY_HUB_PATHS = {
    "Organize PDF": "/organize-pdf",
    "Optimize PDF": "/optimize-pdf",
    "Convert PDF": "/convert-pdf",
    "Edit PDF": "/edit-pdf-tools",
    "PDF Security": "/pdf-security",
    "PDF Intelligence": "/ocr-tools",
}


def hub_slugs() -> list[str]:
    return list(HUBS.keys())


def get_hub(slug: str) -> dict[str, Any] | None:
    hub = HUBS.get(slug)
    if hub is None:
        return None
    category_name = hub["category"]
    tools = []
    for category in tool_categories():
        if category["name"] == category_name:
            tools = category["tools"]
            break
    return {**hub, "slug": slug, "tools": tools}

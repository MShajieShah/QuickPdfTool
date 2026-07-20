from __future__ import annotations

from typing import Any


def _faq(question: str, answer: str) -> dict[str, str]:
    return {"question": question, "answer": answer}


def homepage_content() -> dict[str, Any]:
    return {
        "seo_title": "Free Online PDF Tools — Merge, Convert, Compress & Edit PDFs",
        "seo_description": (
            "Free online PDF tools to merge, split, compress, convert, edit, protect, and OCR PDFs. "
            "Fast, private, no install required."
        ),
        "h1": "Every tool you need to work with PDFs in one place",
        "hero_copy": (
            "Merge, split, compress, convert, edit, and secure PDFs in your browser. "
            "All core tools are free, fast, and processed in temporary private job folders."
        ),
        "steps": [
            "Pick a PDF tool from the catalog that matches your task.",
            "Upload your file and choose any options the tool needs.",
            "Process the document and download the result instantly.",
        ],
        "why_items": [
            {
                "title": "Built for speed",
                "text": "Server-rendered pages and lightweight workflows keep everyday PDF jobs quick.",
            },
            {
                "title": "Privacy-minded processing",
                "text": "Uploads go into randomized temporary folders and are cleaned up automatically.",
            },
            {
                "title": "No install required",
                "text": "Work directly in the browser — merge, convert, edit, compress, and secure PDFs online.",
            },
            {
                "title": "SEO-friendly toolkit",
                "text": "Every tool has its own page so you can find and share the exact workflow you need.",
            },
        ],
        "faqs": [
            _faq(
                "Are these PDF tools free to use?",
                "Yes. The core online PDF tools on this site are free to use for everyday document tasks.",
            ),
            _faq(
                "Do I need to install software?",
                "No. All tools run in your browser. Upload a file, process it online, and download the result.",
            ),
            _faq(
                "Are my uploaded PDFs stored permanently?",
                "No. Files are processed in temporary job folders and removed after download or automatic cleanup.",
            ),
            _faq(
                "What PDF tasks can I do here?",
                "You can merge, split, rotate, compress, convert, edit, watermark, protect, unlock, OCR, redact, and compare PDFs.",
            ),
            _faq(
                "Is there a file size limit?",
                "Yes. Uploads are limited to keep processing reliable. Large files may need compression first.",
            ),
            _faq(
                "Which tool should I start with?",
                "Start with Merge PDF to combine files, Compress PDF to reduce size, or Edit PDF to annotate and adjust pages.",
            ),
        ],
        "seo_block": {
            "title": "Free PDF tools for everyday document work",
            "paragraphs": [
                (
                    "Working with PDFs should not require desktop software for simple jobs. "
                    "This free PDF toolkit helps you merge PDF files, split documents, compress large attachments, "
                    "convert images and Office files, edit pages, add watermarks, protect sensitive files, and run OCR "
                    "on scanned documents — all from one place."
                ),
                (
                    "Each tool has a dedicated page with clear options, practical limits, and related workflows. "
                    "Whether you need to combine invoices, unlock a PDF you own, export pages as images, or make a "
                    "scanned contract searchable, pick the tool, upload your file, and download the result."
                ),
                (
                    "Privacy matters for document processing. Uploads are handled in temporary randomized folders and "
                    "cleaned up automatically after processing. Use these online PDF tools for school, work, and "
                    "business workflows without installing another app."
                ),
            ],
        },
        "popular_slugs": [
            "merge-pdf",
            "compress-pdf",
            "pdf-to-word",
            "word-to-pdf",
            "edit-pdf",
            "jpg-to-pdf",
            "protect-pdf",
            "ocr-pdf",
        ],
    }


TOOL_SEO: dict[str, dict[str, Any]] = {
    "merge-pdf": {
        "seo_title": "Merge PDF Online Free — Combine PDF Files",
        "seo_description": "Merge PDF files online for free. Upload multiple PDFs, reorder them, and download one combined document instantly.",
        "h1": "Merge PDF files online",
        "intro": "Combine two or more PDFs into a single document. Reorder files before merging so pages appear exactly how you need them.",
        "steps": [
            "Upload two or more PDF files.",
            "Drag to reorder the files if needed.",
            "Click Merge PDFs and download the combined file.",
        ],
        "use_cases": [
            "Combine invoices, contracts, or reports into one PDF.",
            "Assemble a packet from scanned pages and digital files.",
            "Create a single attachment for email or uploads.",
        ],
        "faqs": [
            _faq("How many PDFs can I merge?", "You can merge multiple PDFs in one job, subject to the upload count and size limits shown on the form."),
            _faq("Can I change the order before merging?", "Yes. Drag files in the list to set the final page order."),
            _faq("Is merge PDF free?", "Yes. Merge PDF online is free for everyday use."),
        ],
        "related": ["split-pdf", "compress-pdf", "protect-pdf", "reorder-pages", "pdf-to-office"],
    },
    "split-pdf": {
        "seo_title": "Split PDF Online Free — Separate PDF Pages",
        "seo_description": "Split a PDF into multiple files by page ranges. Separate chapters, invoices, or selected pages online for free.",
        "h1": "Split PDF online",
        "intro": "Break one PDF into smaller files using page ranges. Ideal when you only need part of a document.",
        "steps": [
            "Upload the PDF you want to split.",
            "Enter page ranges such as 1-2,3-5.",
            "Process and download the split output.",
        ],
        "use_cases": [
            "Extract a chapter from a long report.",
            "Separate scanned batches into individual documents.",
            "Share only the pages a recipient needs.",
        ],
        "faqs": [
            _faq("How do page ranges work?", "Use commas and hyphens, for example 1-3,5,8-10."),
            _faq("Can I split into single pages?", "Yes. Use ranges like 1,2,3 or 1-1,2-2 depending on how you want files grouped."),
            _faq("Will splitting change page quality?", "No. Split keeps original page content; it only separates pages into new files."),
        ],
        "related": ["merge-pdf", "extract-pages", "remove-pages", "compress-pdf"],
    },
    "rotate-pdf": {
        "seo_title": "Rotate PDF Online Free — Fix Page Orientation",
        "seo_description": "Rotate PDF pages online by 90, 180, or 270 degrees. Fix sideways scans and download the corrected PDF.",
        "h1": "Rotate PDF online",
        "intro": "Fix upside-down or sideways pages. Rotate the whole document or only selected page ranges.",
        "steps": [
            "Upload your PDF.",
            "Choose rotation degrees and optional page ranges.",
            "Download the rotated PDF.",
        ],
        "use_cases": [
            "Correct phone-scanned pages.",
            "Normalize mixed portrait and landscape packets.",
            "Prepare documents for printing.",
        ],
        "faqs": [
            _faq("Can I rotate only some pages?", "Yes. Leave ranges blank for all pages, or specify pages like 1,3-5."),
            _faq("Which angles are supported?", "Common rotations are 90, 180, and 270 degrees."),
            _faq("Does rotation reduce quality?", "Rotation changes orientation; it does not recompress page images by itself."),
        ],
        "related": ["merge-pdf", "split-pdf", "edit-pdf", "extract-pages"],
    },
    "extract-pages": {
        "seo_title": "Extract PDF Pages Online Free",
        "seo_description": "Extract selected pages from a PDF and create a new file. Keep only the pages you need.",
        "h1": "Extract pages from a PDF",
        "intro": "Create a new PDF from selected pages while leaving the original structure behind.",
        "steps": [
            "Upload your PDF.",
            "Enter the pages to extract.",
            "Download the new PDF containing only those pages.",
        ],
        "use_cases": [
            "Pull an appendix from a report.",
            "Save signed signature pages separately.",
            "Create a short handout from a longer deck.",
        ],
        "faqs": [
            _faq("What is the difference between extract and split?", "Extract builds one new PDF from selected pages. Split can produce multiple outputs by ranges."),
            _faq("Can I extract non-consecutive pages?", "Yes. Example: 1,4,9-11."),
            _faq("Is the original PDF changed?", "No. You download a new file with the extracted pages."),
        ],
        "related": ["remove-pages", "split-pdf", "merge-pdf", "compress-pdf"],
    },
    "remove-pages": {
        "seo_title": "Remove PDF Pages Online Free",
        "seo_description": "Delete unwanted pages from a PDF online. Remove cover sheets, blanks, or outdated sections fast.",
        "h1": "Remove pages from a PDF",
        "intro": "Delete pages you no longer need and download a cleaner document.",
        "steps": [
            "Upload the PDF.",
            "Enter the page numbers or ranges to remove.",
            "Download the updated PDF.",
        ],
        "use_cases": [
            "Remove blank pages from scans.",
            "Delete outdated sections before sharing.",
            "Strip cover pages from packets.",
        ],
        "faqs": [
            _faq("Can I remove multiple ranges?", "Yes. Use a list like 2,5-7,12."),
            _faq("What if I remove the wrong pages?", "Re-upload the original and run the tool again with corrected ranges."),
            _faq("Is remove pages free?", "Yes. Removing PDF pages online is free."),
        ],
        "related": ["extract-pages", "split-pdf", "merge-pdf", "compress-pdf"],
    },
    "compress-pdf": {
        "seo_title": "Compress PDF Online Free — Reduce PDF File Size",
        "seo_description": "Compress PDF files online to reduce size for email and uploads while keeping documents usable.",
        "h1": "Compress PDF online",
        "intro": "Shrink large PDFs so they are easier to email, upload, or store. Compression uses available system optimizers when present.",
        "steps": [
            "Upload the PDF you want to shrink.",
            "Start compression.",
            "Download the smaller PDF.",
        ],
        "use_cases": [
            "Meet email attachment limits.",
            "Speed up uploads to portals.",
            "Reduce storage for archived packets.",
        ],
        "faqs": [
            _faq("Will compression lower quality?", "Some size reduction can affect image-heavy pages. Text-heavy PDFs often compress cleanly."),
            _faq("What if compression barely changes size?", "Already-optimized or text-only PDFs may not shrink much."),
            _faq("Should I compress before merging?", "Compressing large scanned files first can make multi-file workflows faster."),
        ],
        "related": ["repair-pdf", "merge-pdf", "pdf-to-images", "protect-pdf"],
    },
    "repair-pdf": {
        "seo_title": "Repair PDF Online Free — Fix Damaged PDFs",
        "seo_description": "Repair damaged or corrupted PDF files online. Rewrite problem documents and recover usable content when possible.",
        "h1": "Repair PDF online",
        "intro": "Attempt to rewrite a damaged PDF so it opens more reliably in viewers and printers.",
        "steps": [
            "Upload the problematic PDF.",
            "Run repair.",
            "Download the rewritten file and test it in your PDF reader.",
        ],
        "use_cases": [
            "Fix PDFs that fail to open.",
            "Recover documents with structure errors.",
            "Prepare files before further editing.",
        ],
        "faqs": [
            _faq("Can every corrupt PDF be fixed?", "No. Severely damaged files may only partially recover or may fail."),
            _faq("Does repair unlock passwords?", "No. Use Unlock PDF when you know the password."),
            _faq("Should I repair before OCR?", "Yes. A healthier file structure often improves later OCR or conversion."),
        ],
        "related": ["compress-pdf", "ocr-pdf", "unlock-pdf", "merge-pdf"],
    },
    "images-to-pdf": {
        "seo_title": "Images to PDF Online Free — JPG PNG to PDF",
        "seo_description": "Convert JPG or PNG images to PDF online. Combine photos or scans into one PDF document for free.",
        "h1": "Convert images to PDF",
        "intro": "Turn JPG and PNG files into a single PDF. Useful for scans, receipts, and photo packets.",
        "steps": [
            "Upload one or more JPG or PNG images.",
            "Process the conversion.",
            "Download the PDF.",
        ],
        "use_cases": [
            "Build a PDF from phone photos.",
            "Package receipts for expenses.",
            "Create a simple scan packet.",
        ],
        "faqs": [
            _faq("Which image formats are supported?", "JPG and PNG are supported on this tool."),
            _faq("Can I convert multiple images at once?", "Yes. Upload multiple images to combine them into one PDF."),
            _faq("Will image quality change?", "Images are placed into PDF pages; very large images may be handled according to processing limits."),
        ],
        "related": ["pdf-to-images", "compress-pdf", "merge-pdf", "ocr-pdf"],
    },
    "pdf-to-images": {
        "seo_title": "PDF to Images Online Free — Export PDF Pages",
        "seo_description": "Convert PDF pages to images online. Export pages as PNG files in a downloadable ZIP.",
        "h1": "Convert PDF to images",
        "intro": "Export each PDF page as an image for slides, previews, or design workflows.",
        "steps": [
            "Upload your PDF.",
            "Convert pages to images.",
            "Download the ZIP of page images.",
        ],
        "use_cases": [
            "Create previews for a website.",
            "Share a single page as an image.",
            "Prepare pages for design tools.",
        ],
        "faqs": [
            _faq("What format do I get?", "Pages are exported as PNG images inside a ZIP file."),
            _faq("Can I convert only one page?", "Extract that page first, then convert, or convert all and keep the page you need."),
            _faq("Are images good for OCR?", "Yes. Exported pages can be used with OCR workflows when text is not selectable."),
        ],
        "related": ["images-to-pdf", "compress-pdf", "extract-pages", "ocr-pdf"],
    },
    "html-to-pdf": {
        "seo_title": "HTML to PDF Online Free — Convert HTML",
        "seo_description": "Convert HTML content to PDF online. Paste HTML and download a printable PDF document.",
        "h1": "Convert HTML to PDF",
        "intro": "Render HTML text into a PDF for archiving, sharing, or printing.",
        "steps": [
            "Paste your HTML content.",
            "Generate the PDF.",
            "Download the result.",
        ],
        "use_cases": [
            "Archive a simple web layout.",
            "Create a printable handout from HTML.",
            "Generate a PDF from templated markup.",
        ],
        "faqs": [
            _faq("Do I need a full webpage URL?", "This tool converts HTML content you provide in the form."),
            _faq("Will complex CSS look perfect?", "Simple HTML converts best. Advanced layouts may differ from browser rendering."),
            _faq("Can I convert Office files here?", "Use Office to PDF for Word, Excel, or PowerPoint files."),
        ],
        "related": ["office-to-pdf", "images-to-pdf", "merge-pdf", "pdf-to-office"],
    },
    "office-to-pdf": {
        "seo_title": "Office to PDF Online Free — Word Excel PPT to PDF",
        "seo_description": "Convert Word, Excel, or PowerPoint files to PDF online when LibreOffice is available on the server.",
        "h1": "Convert Office files to PDF",
        "intro": "Turn DOC, DOCX, XLS, XLSX, PPT, or PPTX files into PDF for reliable sharing and printing.",
        "steps": [
            "Upload an Office document.",
            "Start conversion.",
            "Download the PDF.",
        ],
        "use_cases": [
            "Share a Word contract as PDF.",
            "Freeze an Excel report layout.",
            "Distribute a PowerPoint handout.",
        ],
        "faqs": [
            _faq("Which Office formats are supported?", "Common Word, Excel, and PowerPoint extensions are accepted."),
            _faq("Why might conversion fail?", "Conversion depends on LibreOffice being installed in the runtime environment."),
            _faq("Can I convert PDF back to Word?", "Use PDF to Office for a best-effort editable export."),
        ],
        "related": ["pdf-to-office", "compress-pdf", "protect-pdf", "merge-pdf"],
    },
    "pdf-to-office": {
        "seo_title": "PDF to Office Online Free — PDF to Word",
        "seo_description": "Export PDF text to an editable DOCX file online. Best-effort conversion for documents with selectable text.",
        "h1": "Convert PDF to Office",
        "intro": "Create an editable DOCX from PDF text when the document contains selectable content.",
        "steps": [
            "Upload a text-based PDF.",
            "Run the export.",
            "Download the DOCX file.",
        ],
        "use_cases": [
            "Edit wording from a PDF draft.",
            "Reuse content in Word.",
            "Extract body text for revision.",
        ],
        "faqs": [
            _faq("Does this recreate complex layouts?", "It is best-effort text export. Complex designs may not match the original layout."),
            _faq("What about scanned PDFs?", "Run OCR PDF first so text becomes selectable, then export."),
            _faq("Is Excel or PowerPoint export included?", "This tool focuses on DOCX text export today."),
        ],
        "related": ["office-to-pdf", "ocr-pdf", "edit-pdf", "compress-pdf"],
    },
    "edit-pdf": {
        "seo_title": "Edit PDF Online Free — PDF Editor in Browser",
        "seo_description": "Edit PDF files online. Preview pages, rotate or delete pages, add text, and export your edited PDF.",
        "h1": "Edit PDF online",
        "intro": "Open a PDF in the browser editor to adjust pages, add text, and export a new file.",
        "steps": [
            "Open your PDF in the editor.",
            "Rotate or delete pages, or add text overlays.",
            "Export the edited PDF.",
        ],
        "use_cases": [
            "Quick corrections before sending a file.",
            "Add a note or label on a page.",
            "Remove an unwanted page without another tool.",
        ],
        "faqs": [
            _faq("Can I edit every PDF font perfectly?", "Editable text depends on what the viewer can detect. Some scanned or complex PDFs need OCR or overlays."),
            _faq("Do changes save automatically?", "Changes are queued in the editor and applied when you export."),
            _faq("Can I redact sensitive text here?", "For permanent removal, use Redact PDF after identifying sensitive strings."),
        ],
        "related": ["page-numbers", "watermark-pdf", "rotate-pdf", "redact-pdf"],
    },
    "page-numbers": {
        "seo_title": "Add Page Numbers to PDF Online Free",
        "seo_description": "Stamp page numbers onto a PDF online. Choose a position and download a numbered document.",
        "h1": "Add page numbers to a PDF",
        "intro": "Number every page so printed and shared packets stay easy to reference.",
        "steps": [
            "Upload your PDF.",
            "Choose a page-number position.",
            "Download the numbered PDF.",
        ],
        "use_cases": [
            "Prepare meeting packets.",
            "Number contracts and appendices.",
            "Make printed handouts easier to cite.",
        ],
        "faqs": [
            _faq("Where can numbers appear?", "Common placements include bottom-center and other supported positions on the form."),
            _faq("Can I number only some pages?", "This tool stamps across the document workflow; extract pages first if you need a subset."),
            _faq("Will numbers cover content?", "Choose a position with clear margin space when possible."),
        ],
        "related": ["watermark-pdf", "edit-pdf", "merge-pdf", "protect-pdf"],
    },
    "watermark-pdf": {
        "seo_title": "Watermark PDF Online Free — Add Text Watermark",
        "seo_description": "Add a text watermark to every PDF page online. Mark drafts as confidential before sharing.",
        "h1": "Watermark a PDF",
        "intro": "Stamp diagonal text across pages to mark ownership, confidentiality, or draft status.",
        "steps": [
            "Upload your PDF.",
            "Enter the watermark text.",
            "Download the watermarked file.",
        ],
        "use_cases": [
            "Mark documents CONFIDENTIAL.",
            "Label drafts before review.",
            "Add a company name overlay.",
        ],
        "faqs": [
            _faq("Is image watermark supported?", "This tool applies a text watermark."),
            _faq("Can recipients remove it easily?", "A visible watermark discourages casual reuse; use Protect PDF for access control."),
            _faq("Does watermarking change file permissions?", "No. Pair with Protect PDF if you also need a password."),
        ],
        "related": ["page-numbers", "protect-pdf", "edit-pdf", "sign-pdf"],
    },
    "protect-pdf": {
        "seo_title": "Protect PDF Online Free — Password Protect PDF",
        "seo_description": "Password-protect a PDF online. Encrypt documents to reduce unauthorized access before sharing.",
        "h1": "Protect PDF with a password",
        "intro": "Add password protection so only people with the password can open the file.",
        "steps": [
            "Upload the PDF.",
            "Enter a strong password.",
            "Download the protected PDF.",
        ],
        "use_cases": [
            "Share sensitive contracts securely.",
            "Protect HR or finance documents.",
            "Add a layer of access control before emailing.",
        ],
        "faqs": [
            _faq("What if I forget the password?", "Keep passwords stored safely. Unlock requires the current password."),
            _faq("Is this the same as redaction?", "No. Protection restricts opening; redaction permanently removes content."),
            _faq("Can I remove protection later?", "Yes, with Unlock PDF when you know the password."),
        ],
        "related": ["unlock-pdf", "redact-pdf", "sign-pdf", "watermark-pdf"],
    },
    "unlock-pdf": {
        "seo_title": "Unlock PDF Online Free — Remove PDF Password",
        "seo_description": "Remove PDF password protection when you know the password. Unlock your own files online.",
        "h1": "Unlock a PDF",
        "intro": "Remove password security from a PDF you are allowed to open, then download an unlocked copy.",
        "steps": [
            "Upload the protected PDF.",
            "Enter the current password.",
            "Download the unlocked PDF.",
        ],
        "use_cases": [
            "Open your own archived protected files.",
            "Prepare a document for editing after unlocking.",
            "Remove a password before merging with other files.",
        ],
        "faqs": [
            _faq("Can this crack unknown passwords?", "No. You must provide the correct password for files you are permitted to unlock."),
            _faq("Is unlocking legal?", "Only unlock documents you own or have permission to process."),
            _faq("What next after unlocking?", "You can edit, merge, compress, or OCR the unlocked file."),
        ],
        "related": ["protect-pdf", "edit-pdf", "merge-pdf", "ocr-pdf"],
    },
    "sign-pdf": {
        "seo_title": "Sign PDF Online Free — Add Signature Text",
        "seo_description": "Sign a PDF online by placing visible signature text on pages. Fast e-sign style markup for approvals.",
        "h1": "Sign a PDF online",
        "intro": "Place visible signature text on your PDF pages for simple approval workflows.",
        "steps": [
            "Upload the PDF.",
            "Enter the signature text.",
            "Download the signed PDF.",
        ],
        "use_cases": [
            "Acknowledge receipt on a form.",
            "Add a typed signature line for internal approvals.",
            "Mark a packet as reviewed.",
        ],
        "faqs": [
            _faq("Is this a cryptographic digital certificate?", "This tool places visible signature text. Certificate-based signing is a separate advanced workflow."),
            _faq("Can multiple people sign?", "Run the tool per signer or combine with Edit PDF for additional notes."),
            _faq("Should I protect after signing?", "Yes. Protect PDF helps prevent casual changes after approval."),
        ],
        "related": ["protect-pdf", "edit-pdf", "watermark-pdf", "page-numbers"],
    },
    "ocr-pdf": {
        "seo_title": "OCR PDF Online Free — Make Scanned PDFs Searchable",
        "seo_description": "Run OCR on scanned PDFs online to make text searchable and selectable when OCRmyPDF is available.",
        "h1": "OCR a PDF online",
        "intro": "Convert scanned pages into searchable PDFs so you can find and copy text.",
        "steps": [
            "Upload a scanned or image-based PDF.",
            "Run OCR.",
            "Download the searchable PDF.",
        ],
        "use_cases": [
            "Search archived paper scans.",
            "Copy text from photographed documents.",
            "Prepare scans for PDF to Office export.",
        ],
        "faqs": [
            _faq("Why is OCR required?", "Scans are images. OCR recognizes characters so text becomes selectable."),
            _faq("Does OCR need extra software?", "Yes. This environment uses OCRmyPDF/Tesseract when installed."),
            _faq("Will OCR be perfect?", "Accuracy depends on scan quality, language, and handwriting vs print."),
        ],
        "related": ["pdf-to-office", "compress-pdf", "repair-pdf", "pdf-to-images"],
    },
    "redact-pdf": {
        "seo_title": "Redact PDF Online Free — Remove Sensitive Text",
        "seo_description": "Permanently redact matching text from a PDF online. Remove sensitive names, IDs, or phrases before sharing.",
        "h1": "Redact PDF content",
        "intro": "Search for sensitive strings and permanently remove matching content from the document.",
        "steps": [
            "Upload the PDF.",
            "Enter the text to redact.",
            "Download the redacted PDF.",
        ],
        "use_cases": [
            "Remove personal identifiers before publishing.",
            "Sanitize contracts for sharing.",
            "Black out confidential phrases in reports.",
        ],
        "faqs": [
            _faq("Is redaction permanent?", "Redaction aims to permanently remove matching text rather than only covering it visually."),
            _faq("What if text is inside an image?", "Image-only text may need OCR first or manual image editing outside this flow."),
            _faq("Should I also password-protect the file?", "Yes, if access control is still required after redaction."),
        ],
        "related": ["protect-pdf", "ocr-pdf", "edit-pdf", "unlock-pdf"],
    },
    "compare-pdf": {
        "seo_title": "Compare PDF Online Free — Spot Document Changes",
        "seo_description": "Compare two PDF files online and download a summary report to help spot differences between versions.",
        "h1": "Compare two PDFs",
        "intro": "Upload two PDF versions and get a comparison summary to help review changes.",
        "steps": [
            "Upload the original PDF and the revised PDF.",
            "Run comparison.",
            "Download the summary report ZIP.",
        ],
        "use_cases": [
            "Review contract revisions.",
            "Check policy document updates.",
            "Validate that a regenerated PDF matches expectations.",
        ],
        "faqs": [
            _faq("How many files do I upload?", "Upload exactly two PDFs: the baseline and the comparison file."),
            _faq("Does it highlight every visual change?", "It produces a comparison summary report rather than a full visual diff viewer."),
            _faq("What if files are scans?", "OCR both files first for better text-oriented comparison."),
        ],
        "related": ["edit-pdf", "ocr-pdf", "merge-pdf", "redact-pdf"],
    },
    "reorder-pages": {
        "seo_title": "Reorder PDF Pages Online Free",
        "seo_description": "Rearrange PDF page order online. Enter a custom sequence and download the reorganized document.",
        "h1": "Reorder PDF pages",
        "intro": "Put pages in any order using a custom sequence such as 3,1,2,4.",
        "steps": ["Upload your PDF.", "Enter the new page order.", "Download the rearranged PDF."],
        "use_cases": ["Fix scanned page order.", "Move appendices.", "Prepare print packets."],
        "faqs": [
            _faq("What order format should I use?", "Use commas and ranges, for example 3,1,2 or 5-7,1-4."),
            _faq("Can I drop pages while reordering?", "Yes. Only listed pages are included in the output."),
            _faq("Is reorder free?", "Yes."),
        ],
        "related": ["merge-pdf", "extract-pages", "split-pdf", "remove-pages"],
    },
    "crop-pdf": {
        "seo_title": "Crop PDF Online Free — Trim Page Margins",
        "seo_description": "Crop PDF margins online to tighten page edges. Enter a margin in points and download the cropped file.",
        "h1": "Crop PDF pages",
        "intro": "Trim equal margins from every page to remove excess whitespace or scanner borders.",
        "steps": ["Upload your PDF.", "Enter a margin in points.", "Download the cropped PDF."],
        "use_cases": ["Remove scanner borders.", "Tighten slides for printing.", "Clean up wide margins."],
        "faqs": [
            _faq("What does 36 points mean?", "About half an inch. 72 points is roughly one inch."),
            _faq("Can I crop only one page?", "This tool crops every page equally. Extract a page first for single-page crops."),
            _faq("What if the margin is too large?", "The tool rejects margins that would erase the page content box."),
        ],
        "related": ["rotate-pdf", "compress-pdf", "extract-pages", "edit-pdf"],
    },
    "remove-watermark": {
        "seo_title": "Remove PDF Watermark Online Free",
        "seo_description": "Remove matching watermark text from a PDF online. Permanently clear text watermarks you control.",
        "h1": "Remove PDF watermark text",
        "intro": "Search for watermark text and permanently remove matching occurrences from the document.",
        "steps": ["Upload the PDF.", "Enter the watermark text.", "Download the cleaned file."],
        "use_cases": ["Clear draft labels.", "Remove obsolete confidential marks.", "Clean files before final delivery."],
        "faqs": [
            _faq("Does this remove image watermarks?", "It targets matching text. Image-based watermarks need a different workflow."),
            _faq("Is removal permanent?", "Matching text is redacted permanently from the PDF content."),
            _faq("What if no matches are found?", "Check spelling, capitalization, and whether the mark is an image."),
        ],
        "related": ["watermark-pdf", "redact-pdf", "edit-pdf", "protect-pdf"],
    },
    "word-to-pdf": {
        "seo_title": "Word to PDF Online Free — DOC DOCX Converter",
        "seo_description": "Convert Word DOC or DOCX files to PDF online for free when LibreOffice is available.",
        "h1": "Convert Word to PDF",
        "intro": "Turn Word documents into PDF for consistent sharing and printing.",
        "steps": ["Upload a DOC or DOCX file.", "Convert to PDF.", "Download the result."],
        "use_cases": ["Share final contracts.", "Freeze formatting for review.", "Prepare printable handouts."],
        "faqs": [
            _faq("Which Word formats are supported?", "DOC and DOCX."),
            _faq("Why might conversion fail?", "The server needs LibreOffice installed."),
            _faq("Can I convert back?", "Yes, with PDF to Word for best-effort text export."),
        ],
        "related": ["pdf-to-word", "office-to-pdf", "protect-pdf", "merge-pdf"],
    },
    "excel-to-pdf": {
        "seo_title": "Excel to PDF Online Free — XLS XLSX Converter",
        "seo_description": "Convert Excel spreadsheets to PDF online for free when LibreOffice is available.",
        "h1": "Convert Excel to PDF",
        "intro": "Export spreadsheets to PDF for sharing layouts that stay readable.",
        "steps": ["Upload an XLS or XLSX file.", "Convert to PDF.", "Download the PDF."],
        "use_cases": ["Share finance summaries.", "Archive monthly reports.", "Print spreadsheet snapshots."],
        "faqs": [
            _faq("Are macros preserved?", "No. PDF is a static snapshot."),
            _faq("Wide sheets?", "Very wide sheets may paginate depending on LibreOffice settings."),
            _faq("Can I export PDF data back to Excel?", "Use PDF to Excel for text CSV export."),
        ],
        "related": ["pdf-to-excel", "office-to-pdf", "compress-pdf", "protect-pdf"],
    },
    "ppt-to-pdf": {
        "seo_title": "PowerPoint to PDF Online Free — PPT PPTX",
        "seo_description": "Convert PowerPoint PPT or PPTX files to PDF online for free when LibreOffice is available.",
        "h1": "Convert PowerPoint to PDF",
        "intro": "Turn slideshows into PDF handouts that open everywhere.",
        "steps": ["Upload a PPT or PPTX file.", "Convert to PDF.", "Download the handout."],
        "use_cases": ["Share slide decks.", "Print presentation handouts.", "Archive final versions."],
        "faqs": [
            _faq("Are animations kept?", "No. PDF captures static slides."),
            _faq("Supported formats?", "PPT and PPTX."),
            _faq("Need editable slides later?", "Keep the original PowerPoint file."),
        ],
        "related": ["pdf-to-ppt", "office-to-pdf", "compress-pdf", "merge-pdf"],
    },
    "pdf-to-word": {
        "seo_title": "PDF to Word Online Free — PDF to DOCX",
        "seo_description": "Convert PDF to Word DOCX online with best-effort text export for editable documents.",
        "h1": "Convert PDF to Word",
        "intro": "Export selectable PDF text into a DOCX file you can edit in Word.",
        "steps": ["Upload a text-based PDF.", "Export to DOCX.", "Review and edit in Word."],
        "use_cases": ["Revise PDF drafts.", "Reuse contract wording.", "Edit reports."],
        "faqs": [
            _faq("Scanned PDFs?", "Run OCR first."),
            _faq("Perfect layout?", "This is best-effort text export, not a pixel-perfect redesign."),
            _faq("Other formats?", "Try PDF to Excel or PDF to TXT."),
        ],
        "related": ["word-to-pdf", "ocr-pdf", "pdf-to-txt", "edit-pdf"],
    },
    "pdf-to-excel": {
        "seo_title": "PDF to Excel Online Free — PDF to CSV",
        "seo_description": "Export PDF text into a CSV file for spreadsheet workflows.",
        "h1": "Convert PDF to Excel (CSV)",
        "intro": "Extract page text into a CSV you can open in Excel or Google Sheets.",
        "steps": ["Upload your PDF.", "Export CSV.", "Open the file in Excel."],
        "use_cases": ["Pull report text into sheets.", "Quick data capture from text PDFs.", "Archive extracted content."],
        "faqs": [
            _faq("Does it detect every table?", "It exports page text to CSV; complex tables may need cleanup."),
            _faq("Scanned tables?", "OCR first for better text extraction."),
            _faq("Want Word instead?", "Use PDF to Word."),
        ],
        "related": ["excel-to-pdf", "pdf-to-word", "ocr-pdf", "pdf-to-txt"],
    },
    "pdf-to-ppt": {
        "seo_title": "PDF to PowerPoint Online Free — Text Outline",
        "seo_description": "Export PDF text as an outline you can paste into PowerPoint.",
        "h1": "Convert PDF to PowerPoint outline",
        "intro": "Extract PDF text into a plain-text outline for rebuilding slides.",
        "steps": ["Upload the PDF.", "Export the outline.", "Paste content into PowerPoint."],
        "use_cases": ["Rebuild decks from PDF exports.", "Recover slide wording.", "Draft presentations from reports."],
        "faqs": [
            _faq("Do I get a PPTX file?", "This export provides a text outline for manual slide rebuilding."),
            _faq("Keep original slides?", "Convert PPT to PDF when you need a static handout of the original deck."),
            _faq("Scanned slides?", "OCR the PDF first."),
        ],
        "related": ["ppt-to-pdf", "pdf-to-word", "ocr-pdf", "pdf-to-images"],
    },
    "jpg-to-pdf": {
        "seo_title": "JPG to PDF Online Free — Convert Images",
        "seo_description": "Convert JPG images to PDF online. Combine one or more photos into a single PDF.",
        "h1": "Convert JPG to PDF",
        "intro": "Turn JPG photos and scans into a PDF packet.",
        "steps": ["Upload JPG files.", "Convert to PDF.", "Download the document."],
        "use_cases": ["Receipt packets.", "Photo evidence PDFs.", "Phone scan collections."],
        "faqs": [
            _faq("Multiple images?", "Yes. Upload more than one JPG."),
            _faq("PNG support?", "Use PNG to PDF."),
            _faq("Need OCR afterward?", "Yes, if the images contain text you want searchable."),
        ],
        "related": ["png-to-pdf", "images-to-pdf", "pdf-to-jpg", "ocr-pdf"],
    },
    "png-to-pdf": {
        "seo_title": "PNG to PDF Online Free — Convert Images",
        "seo_description": "Convert PNG images to PDF online. Combine screenshots or graphics into one PDF.",
        "h1": "Convert PNG to PDF",
        "intro": "Place PNG images into a PDF for sharing and archiving.",
        "steps": ["Upload PNG files.", "Convert to PDF.", "Download the result."],
        "use_cases": ["Screenshot packets.", "UI capture archives.", "Transparent graphic exports."],
        "faqs": [
            _faq("Multiple PNGs?", "Yes."),
            _faq("JPG instead?", "Use JPG to PDF."),
            _faq("Can I go back to images?", "Use PDF to PNG."),
        ],
        "related": ["jpg-to-pdf", "images-to-pdf", "pdf-to-png", "compress-pdf"],
    },
    "pdf-to-jpg": {
        "seo_title": "PDF to JPG Online Free — Export Pages",
        "seo_description": "Convert PDF pages to JPG images online and download them in a ZIP file.",
        "h1": "Convert PDF to JPG",
        "intro": "Export each page as a JPG for previews, uploads, or design tools.",
        "steps": ["Upload a PDF.", "Export JPG pages.", "Download the ZIP."],
        "use_cases": ["Social previews.", "CMS uploads.", "Design references."],
        "faqs": [
            _faq("One ZIP?", "Yes. Each page becomes a JPG inside the ZIP."),
            _faq("Need PNG?", "Use PDF to PNG."),
            _faq("Quality?", "Pages render at a high preview resolution."),
        ],
        "related": ["pdf-to-png", "jpg-to-pdf", "pdf-to-images", "compress-pdf"],
    },
    "pdf-to-png": {
        "seo_title": "PDF to PNG Online Free — Export Pages",
        "seo_description": "Convert PDF pages to PNG images online and download them in a ZIP file.",
        "h1": "Convert PDF to PNG",
        "intro": "Export crisp PNG page images from any PDF.",
        "steps": ["Upload a PDF.", "Export PNG pages.", "Download the ZIP."],
        "use_cases": ["Transparent-friendly graphics workflows.", "Documentation screenshots.", "Design comps."],
        "faqs": [
            _faq("JPG instead?", "Use PDF to JPG."),
            _faq("All pages?", "Yes, every page is exported."),
            _faq("Can I rebuild a PDF?", "Use PNG to PDF."),
        ],
        "related": ["pdf-to-jpg", "png-to-pdf", "pdf-to-images", "images-to-pdf"],
    },
    "pdf-to-txt": {
        "seo_title": "PDF to TXT Online Free — Extract Text",
        "seo_description": "Extract text from a PDF into a plain TXT file online for free.",
        "h1": "Convert PDF to TXT",
        "intro": "Pull selectable text out of a PDF for notes, search, or migration.",
        "steps": ["Upload a PDF.", "Extract text.", "Download the TXT file."],
        "use_cases": ["Copy body content.", "Feed text into other tools.", "Archive plain-text versions."],
        "faqs": [
            _faq("Scanned PDFs?", "Run OCR first."),
            _faq("Need Word formatting?", "Use PDF to Word."),
            _faq("Encoding?", "Output is UTF-8 text."),
        ],
        "related": ["txt-to-pdf", "pdf-to-word", "ocr-pdf", "pdf-to-excel"],
    },
    "txt-to-pdf": {
        "seo_title": "TXT to PDF Online Free — Convert Text",
        "seo_description": "Convert plain text into a simple PDF document online for free.",
        "h1": "Convert TXT to PDF",
        "intro": "Paste plain text and download a clean printable PDF.",
        "steps": ["Paste your text.", "Generate the PDF.", "Download the file."],
        "use_cases": ["Quick notes as PDF.", "Archive plain text.", "Create simple handouts."],
        "faqs": [
            _faq("Do I upload a .txt file?", "Paste the text into the form for this tool."),
            _faq("Complex formatting?", "This creates a simple text PDF. Use Word to PDF for rich layouts."),
            _faq("Can I extract again?", "Yes, with PDF to TXT."),
        ],
        "related": ["pdf-to-txt", "html-to-pdf", "word-to-pdf", "merge-pdf"],
    },
}

# Keep related links limited to tools that exist in this registry.
for slug, data in TOOL_SEO.items():
    data["related"] = [item for item in data.get("related", []) if item in TOOL_SEO]

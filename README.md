# QuickPDFTool

Free online PDF toolkit built with FastAPI and server-rendered Jinja templates. Merge, split, compress, convert, edit, protect, and OCR PDFs in the browser — with SEO-friendly pages, category hubs, and a how-to blog.

**Live locally:** [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

---

## Features

- **36 PDF tools** across Organize, Optimize, Convert, Edit, Security, and Intelligence
- **SEO system** — unique titles, meta descriptions, canonical URLs, Open Graph, Twitter cards, JSON-LD (WebApplication / HowTo / FAQPage / BreadcrumbList)
- **Category hubs** — `/organize-pdf`, `/convert-pdf`, `/optimize-pdf`, `/edit-pdf-tools`, `/pdf-security`, `/ocr-tools`
- **Blog** — Markdown guides under `/blog` with related-tool links
- **iLovePDF-style UI** — tool cards, filter chips, mega footer, nav dropdowns
- **Privacy-minded processing** — randomized temp job folders + automatic cleanup
- **Rate limiting** — in-memory limiter on processing endpoints

---

## Stack

| Layer | Tech |
|--------|------|
| API / web | FastAPI + Uvicorn |
| Templates | Jinja2 (SSR) |
| Frontend | Plain CSS + vanilla JS |
| PDF | pypdf, PyMuPDF, reportlab, Pillow, img2pdf, python-docx, ocrmypdf |
| System (Docker) | Ghostscript, LibreOffice, qpdf, Tesseract |
| Tests | pytest + httpx |

---

## Quick start (Docker)

```bash
docker compose up -d --build
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

```bash
# Smoke test inside the container
docker compose run --rm web python scripts/smoke_merge.py

# Stop
docker compose down
```

> Use `docker compose` (v2), not legacy `docker-compose` v1 — v1 can fail with `KeyError: 'ContainerConfig'` on newer Docker Engine.

---

## Local development

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Optional system packages (for full convert / compress / OCR locally):

```bash
# Debian / Ubuntu
sudo apt-get install -y ghostscript libreoffice qpdf tesseract-ocr
```

---

## PDF tools

### Organize PDF

| Tool | Path |
|------|------|
| Merge PDF | `/merge-pdf` |
| Split PDF | `/split-pdf` |
| Rotate PDF | `/rotate-pdf` |
| Extract Pages | `/extract-pages` |
| Remove Pages | `/remove-pages` |
| Reorder Pages | `/reorder-pages` |
| Crop PDF | `/crop-pdf` |

### Optimize PDF

| Tool | Path |
|------|------|
| Compress PDF | `/compress-pdf` |
| Repair PDF | `/repair-pdf` |

### Convert PDF

| Tool | Path |
|------|------|
| Images to PDF / PDF to Images | `/images-to-pdf`, `/pdf-to-images` |
| JPG / PNG converters | `/jpg-to-pdf`, `/png-to-pdf`, `/pdf-to-jpg`, `/pdf-to-png` |
| Word / Excel / PPT | `/word-to-pdf`, `/excel-to-pdf`, `/ppt-to-pdf` |
| PDF to Word / Excel / PPT | `/pdf-to-word`, `/pdf-to-excel`, `/pdf-to-ppt` |
| Office hub tools | `/office-to-pdf`, `/pdf-to-office` |
| HTML / TXT | `/html-to-pdf`, `/txt-to-pdf`, `/pdf-to-txt` |

### Edit PDF

| Tool | Path |
|------|------|
| Online PDF Editor | `/edit-pdf` |
| Add Page Numbers | `/page-numbers` |
| Watermark PDF | `/watermark-pdf` |
| Remove Watermark | `/remove-watermark` |

### PDF Security

| Tool | Path |
|------|------|
| Protect PDF | `/protect-pdf` |
| Unlock PDF | `/unlock-pdf` |
| Sign PDF | `/sign-pdf` |

### PDF Intelligence

| Tool | Path |
|------|------|
| OCR PDF | `/ocr-pdf` |
| Redact PDF | `/redact-pdf` |
| Compare PDF | `/compare-pdf` |

### Capability notes

- **Office → PDF** needs LibreOffice in the environment (included in Docker).
- **OCR** needs OCRmyPDF + Tesseract (included in Docker).
- **Compress** prefers Ghostscript when available.
- **PDF to Excel** exports CSV text; **PDF to PPT** exports a text outline (not a full PPTX rebuild).
- **Watermark / remove watermark** operate on matching text.

---

## Other routes

| Path | Description |
|------|-------------|
| `/` | Homepage |
| `/blog`, `/blog/{slug}` | Guides (Markdown in `content/blog/`) |
| `/organize-pdf`, `/convert-pdf`, … | Category hubs |
| `/about`, `/contact`, `/privacy-policy`, `/terms-of-service` | Static pages |
| `/sitemap.xml` | Dynamic sitemap |
| `/robots.txt` | Crawler rules |

---

## Project structure

```text
app/
  main.py              App factory, homepage, sitemap, robots, static pages
  config.py            Brand, limits, paths
  tools.py             Tool catalog (homepage + hubs)
  routes/              merge, tools, hubs, blog
  services/            PDF processing, storage, cleanup, rate limit, blog loader
  seo/                 SEO registry, JSON-LD, hub metadata, tool content
content/blog/          Markdown posts (frontmatter + body)
templates/             Jinja pages + partials (SEO head, FAQ, icons, …)
public/assets/         CSS + JS
tests/                 pytest suite
scripts/               Smoke scripts
tmp_uploads/           Runtime job folders (gitignored)
Dockerfile
docker-compose.yml
```

---

## SEO & content

Each tool page includes:

- Unique SEO title + meta description + H1
- Canonical + Open Graph + Twitter tags
- JSON-LD structured data
- How-to steps, use cases, FAQ, related tools

Blog posts live in `content/blog/*.md`:

```markdown
---
title: How to Merge PDF Files Online
description: …
date: 2026-07-20
related_tools: merge-pdf,split-pdf,compress-pdf
---

## Steps
…
```

---

## Tests

```bash
pytest
# or
PYTHONPATH=. python3 -m pytest -q
```

Covered smoke areas: homepage/SEO, merge, hubs, blog, new convert/organize tools, core PDF helpers.

---

## Temporary uploads & cleanup

Uploads are stored under `tmp_uploads/<random-job-id>/` and removed after successful download. A cleanup-on-access pass also deletes jobs older than **1 hour**.

Production cron example:

```bash
python -m app.cli
```

```cron
0 * * * * cd /path/to/pdf-tools-saas && /path/to/.venv/bin/python -m app.cli
```

---

## Limits

| Limit | Default |
|-------|---------|
| Max upload size | 50 MB per file |
| Max merge files | 25 |
| Rate limit | 30 requests / client / minute (in-memory) |

For multi-worker production, replace the in-memory rate limiter with Redis (or similar).

---

## Configuration

Key settings in `app/config.py`:

- `APP_NAME` — brand display name (`QuickPDFTool`)
- `MAX_UPLOAD_BYTES`, `MAX_MERGE_FILES`
- `JOB_TTL_SECONDS`
- `RATE_LIMIT_REQUESTS`, `RATE_LIMIT_WINDOW_SECONDS`

---

## Adding a new tool

1. Add a `ToolItem` in `app/tools.py`
2. Add `TOOL_PAGES` entry + handler branch in `app/routes/tools.py`
3. Implement processing in `app/services/pdf.py`
4. Add SEO copy in `app/seo/tool_content.py`
5. Add an icon branch in `templates/partials/tool_icon.html` if needed
6. Add tests under `tests/`

Sitemap and homepage categories update automatically from the catalog.

---

## License / usage

Use only with documents you own or have permission to process. Review Privacy Policy and Terms before public launch, and replace placeholder contact details.

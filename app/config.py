import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
PUBLIC_DIR = BASE_DIR / "public"
TEMPLATES_DIR = BASE_DIR / "templates"

# Vercel serverless filesystem is read-only except /tmp.
ON_VERCEL = bool(os.environ.get("VERCEL") or os.environ.get("VERCEL_ENV"))
TMP_UPLOADS_DIR = (
    Path("/tmp/quickpdftool_uploads") if ON_VERCEL else BASE_DIR / "tmp_uploads"
)

APP_NAME = "QuickPDFTool"

MAX_UPLOAD_BYTES = 50 * 1024 * 1024
MAX_MERGE_FILES = 25
JOB_TTL_SECONDS = 60 * 60

RATE_LIMIT_REQUESTS = 30
RATE_LIMIT_WINDOW_SECONDS = 60

ALLOWED_PDF_MIME_TYPES = {
    "application/pdf",
    "application/x-pdf",
    "application/acrobat",
    "applications/vnd.pdf",
    "text/pdf",
    "text/x-pdf",
    "application/octet-stream",
}

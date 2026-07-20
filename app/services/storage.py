import secrets
from pathlib import Path

from app.config import TMP_UPLOADS_DIR


def ensure_upload_root(root: Path = TMP_UPLOADS_DIR) -> None:
    root.mkdir(parents=True, exist_ok=True)


def create_job_dir(root: Path = TMP_UPLOADS_DIR) -> Path:
    ensure_upload_root(root)

    for _ in range(10):
        job_dir = root / secrets.token_urlsafe(24)
        try:
            job_dir.mkdir(mode=0o700)
            return job_dir
        except FileExistsError:
            continue

    raise RuntimeError("Could not create a temporary job directory.")


def random_pdf_path(job_dir: Path, index: int) -> Path:
    return job_dir / f"{index:03d}-{secrets.token_hex(16)}.pdf"

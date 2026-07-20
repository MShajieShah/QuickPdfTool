import shutil
import time
from pathlib import Path

from app.config import JOB_TTL_SECONDS, TMP_UPLOADS_DIR


def cleanup_old_jobs(root: Path = TMP_UPLOADS_DIR, ttl_seconds: int = JOB_TTL_SECONDS) -> int:
    root.mkdir(parents=True, exist_ok=True)
    cutoff = time.time() - ttl_seconds
    removed = 0

    for child in root.iterdir():
        if not child.is_dir():
            continue
        try:
            if child.stat().st_mtime < cutoff:
                shutil.rmtree(child, ignore_errors=True)
                removed += 1
        except OSError:
            continue

    return removed


def remove_job_dir(job_dir: Path) -> None:
    try:
        root = TMP_UPLOADS_DIR.resolve()
        target = job_dir.resolve()
        if target == root or root not in target.parents:
            return
        shutil.rmtree(target, ignore_errors=True)
    except OSError:
        pass

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Any

from app.config import BASE_DIR

try:
    import markdown as markdown_lib
except Exception:  # pragma: no cover - fallback for missing package
    markdown_lib = None


CONTENT_DIR = BASE_DIR / "content" / "blog"


@dataclass(frozen=True)
class BlogPost:
    slug: str
    title: str
    description: str
    date: str
    related_tools: list[str]
    body_html: str
    body_markdown: str


def _parse_frontmatter(raw: str) -> tuple[dict[str, str], str]:
    if not raw.startswith("---"):
        return {}, raw
    parts = raw.split("---", 2)
    if len(parts) < 3:
        return {}, raw
    meta: dict[str, str] = {}
    for line in parts[1].strip().splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        meta[key.strip()] = value.strip().strip('"').strip("'")
    return meta, parts[2].strip()


def _render_markdown(text: str) -> str:
    if markdown_lib is not None:
        return markdown_lib.markdown(text, extensions=["extra", "sane_lists"])
    # Minimal fallback renderer
    lines = []
    for line in text.splitlines():
        if line.startswith("### "):
            lines.append(f"<h3>{line[4:]}</h3>")
        elif line.startswith("## "):
            lines.append(f"<h2>{line[3:]}</h2>")
        elif line.startswith("# "):
            lines.append(f"<h2>{line[2:]}</h2>")
        elif line.startswith("- "):
            lines.append(f"<li>{line[2:]}</li>")
        elif not line.strip():
            lines.append("")
        else:
            safe = re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2">\1</a>', line)
            lines.append(f"<p>{safe}</p>")
    html = "\n".join(lines)
    html = html.replace("<li>", "<ul><li>", 1)
    return html


def list_posts() -> list[BlogPost]:
    if not CONTENT_DIR.exists():
        return []
    posts: list[BlogPost] = []
    for path in sorted(CONTENT_DIR.glob("*.md"), reverse=True):
        post = load_post(path.stem)
        if post is not None:
            posts.append(post)
    posts.sort(key=lambda item: item.date, reverse=True)
    return posts


def load_post(slug: str) -> BlogPost | None:
    path = CONTENT_DIR / f"{slug}.md"
    if not path.exists():
        return None
    meta, body = _parse_frontmatter(path.read_text(encoding="utf-8"))
    related = [item.strip() for item in meta.get("related_tools", "").split(",") if item.strip()]
    return BlogPost(
        slug=slug,
        title=meta.get("title", slug.replace("-", " ").title()),
        description=meta.get("description", ""),
        date=meta.get("date", date.today().isoformat()),
        related_tools=related,
        body_html=_render_markdown(body),
        body_markdown=body,
    )


def blog_index_context() -> dict[str, Any]:
    posts = list_posts()
    return {
        "posts": [
            {
                "slug": post.slug,
                "title": post.title,
                "description": post.description,
                "date": post.date,
            }
            for post in posts
        ]
    }

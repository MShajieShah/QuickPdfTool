from __future__ import annotations

from typing import Any

from fastapi import Request

from app.config import APP_NAME
from app.seo.schema import absolute_url, build_jsonld_scripts
from app.seo.tool_content import TOOL_SEO, homepage_content
from app.tools import tool_by_slug


def related_tools(slugs: list[str]) -> list[dict[str, str]]:
    items: list[dict[str, str]] = []
    for slug in slugs:
        tool = tool_by_slug(slug)
        if tool is None:
            continue
        items.append(
            {
                "name": tool.title,
                "slug": slug,
                "summary": tool.description,
                "icon": tool.icon,
                "category": tool.category,
            }
        )
    return items


def tool_page_seo(request: Request, slug: str) -> dict[str, Any]:
    content = TOOL_SEO.get(slug)
    tool = tool_by_slug(slug)
    if content is None or tool is None:
        path = f"/{slug}"
        title = tool.title if tool else slug
        description = tool.description if tool else ""
        return base_seo(
            request,
            title=title,
            description=description,
            path=path,
            h1=title,
        )

    path = f"/{slug}"
    canonical = absolute_url(request, path)
    breadcrumbs = [
        {"name": "Home", "url": absolute_url(request, "")},
        {"name": tool.category, "url": absolute_url(request, "") + f"#cat-{tool.category.lower().replace(' ', '-')}"},
        {"name": content["h1"], "url": canonical},
    ]
    faqs = content.get("faqs", [])
    steps = content.get("steps", [])
    return {
        "app_name": APP_NAME,
        "title": content["seo_title"],
        "description": content["seo_description"],
        "canonical_url": canonical,
        "og_type": "website",
        "og_title": content["seo_title"],
        "og_description": content["seo_description"],
        "og_url": canonical,
        "twitter_card": "summary_large_image",
        "h1": content["h1"],
        "intro": content.get("intro", tool.description),
        "steps": steps,
        "use_cases": content.get("use_cases", []),
        "faqs": faqs,
        "related_tools": related_tools(content.get("related", [])),
        "breadcrumbs": [
            {"name": "Home", "url": "/"},
            {"name": tool.category, "url": f"/#cat-{tool.category.lower().replace(' ', '-')}"},
            {"name": content["h1"], "url": path},
        ],
        "jsonld_scripts": build_jsonld_scripts(
            request,
            path=path,
            title=content["seo_title"],
            description=content["seo_description"],
            faqs=faqs,
            steps=steps,
            breadcrumbs=breadcrumbs,
        ),
        "category": tool.category,
        "tool_icon": tool.icon,
    }


def homepage_seo(request: Request) -> dict[str, Any]:
    content = homepage_content()
    path = "/"
    canonical = absolute_url(request, "")
    faqs = content["faqs"]
    steps = content["steps"]
    return {
        "app_name": APP_NAME,
        "title": content["seo_title"],
        "description": content["seo_description"],
        "canonical_url": canonical,
        "og_type": "website",
        "og_title": content["seo_title"],
        "og_description": content["seo_description"],
        "og_url": canonical,
        "twitter_card": "summary_large_image",
        "h1": content["h1"],
        "hero_copy": content["hero_copy"],
        "steps": steps,
        "faqs": faqs,
        "seo_block": content["seo_block"],
        "why_items": content["why_items"],
        "popular_slugs": content["popular_slugs"],
        "jsonld_scripts": build_jsonld_scripts(
            request,
            path=path,
            title=content["seo_title"],
            description=content["seo_description"],
            faqs=faqs,
            steps=steps,
            include_org=True,
        ),
    }


def static_page_seo(request: Request, *, title: str, description: str, path: str) -> dict[str, Any]:
    return base_seo(request, title=title, description=description, path=path, h1=title)


def base_seo(
    request: Request,
    *,
    title: str,
    description: str,
    path: str,
    h1: str | None = None,
) -> dict[str, Any]:
    canonical = absolute_url(request, path if path != "/" else "")
    return {
        "app_name": APP_NAME,
        "title": title,
        "description": description,
        "canonical_url": canonical,
        "og_type": "website",
        "og_title": title,
        "og_description": description,
        "og_url": canonical,
        "twitter_card": "summary_large_image",
        "h1": h1 or title,
        "jsonld_scripts": build_jsonld_scripts(
            request,
            path=path,
            title=title,
            description=description,
        ),
    }


def popular_tools(slugs: list[str] | None = None) -> list[dict[str, str]]:
    chosen = slugs or homepage_content()["popular_slugs"]
    return related_tools(chosen)


def all_tools_for_footer() -> list[dict[str, Any]]:
    from app.tools import tool_categories

    return tool_categories()

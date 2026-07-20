from __future__ import annotations

import json
from typing import Any

from fastapi import Request

from app.config import APP_NAME


def absolute_url(request: Request, path: str = "") -> str:
    base = str(request.base_url).rstrip("/")
    if not path:
        return f"{base}/"
    if not path.startswith("/"):
        path = f"/{path}"
    return f"{base}{path}"


def web_application_schema(
    *,
    name: str,
    description: str,
    url: str,
    app_name: str = APP_NAME,
) -> dict[str, Any]:
    return {
        "@context": "https://schema.org",
        "@type": "WebApplication",
        "name": name,
        "applicationCategory": "BusinessApplication",
        "operatingSystem": "Web",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "description": description,
        "url": url,
        "provider": {"@type": "Organization", "name": app_name, "url": url.rsplit("/", 1)[0] + "/" if "/" in url else url},
    }


def howto_schema(*, name: str, description: str, steps: list[str], url: str) -> dict[str, Any]:
    return {
        "@context": "https://schema.org",
        "@type": "HowTo",
        "name": name,
        "description": description,
        "url": url,
        "step": [
            {
                "@type": "HowToStep",
                "position": index,
                "name": f"Step {index}",
                "text": step,
            }
            for index, step in enumerate(steps, start=1)
        ],
    }


def faq_schema(faqs: list[dict[str, str]]) -> dict[str, Any]:
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": item["question"],
                "acceptedAnswer": {"@type": "Answer", "text": item["answer"]},
            }
            for item in faqs
        ],
    }


def breadcrumb_schema(items: list[dict[str, str]]) -> dict[str, Any]:
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": index,
                "name": item["name"],
                "item": item["url"],
            }
            for index, item in enumerate(items, start=1)
        ],
    }


def organization_schema(*, url: str, app_name: str = APP_NAME) -> dict[str, Any]:
    return {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": app_name,
        "url": url,
        "description": "Free online PDF tools for merging, converting, editing, compressing, and securing documents.",
    }


def dumps_jsonld(data: dict[str, Any] | list[dict[str, Any]]) -> str:
    return json.dumps(data, ensure_ascii=True, separators=(",", ":"))


def build_jsonld_scripts(
    request: Request,
    *,
    path: str,
    title: str,
    description: str,
    faqs: list[dict[str, str]] | None = None,
    steps: list[str] | None = None,
    breadcrumbs: list[dict[str, str]] | None = None,
    include_org: bool = False,
) -> list[str]:
    url = absolute_url(request, path if path != "/" else "")
    home = absolute_url(request, "")
    scripts: list[str] = [
        dumps_jsonld(web_application_schema(name=title, description=description, url=url)),
    ]
    if include_org:
        scripts.append(dumps_jsonld(organization_schema(url=home)))
    if steps:
        scripts.append(dumps_jsonld(howto_schema(name=title, description=description, steps=steps, url=url)))
    if faqs:
        scripts.append(dumps_jsonld(faq_schema(faqs)))
    if breadcrumbs:
        scripts.append(dumps_jsonld(breadcrumb_schema(breadcrumbs)))
    return scripts

from __future__ import annotations

from fastapi import APIRouter, HTTPException, Request

from app.seo import related_tools, static_page_seo
from app.seo.hubs import HUBS, get_hub
from app.seo.schema import absolute_url, build_jsonld_scripts
from app.web import templates

router = APIRouter()


async def _render_hub(request: Request, hub_slug: str):
    hub = get_hub(hub_slug)
    if hub is None:
        raise HTTPException(status_code=404)

    path = f"/{hub_slug}"
    canonical = absolute_url(request, path)
    breadcrumbs = [
        {"name": "Home", "url": absolute_url(request, "")},
        {"name": hub["h1"], "url": canonical},
    ]
    seo = static_page_seo(
        request,
        title=hub["seo_title"],
        description=hub["seo_description"],
        path=path,
    )
    seo.update(
        {
            "h1": hub["h1"],
            "intro": hub["intro"],
            "hub": hub,
            "breadcrumbs": [
                {"name": "Home", "url": "/"},
                {"name": hub["h1"], "url": path},
            ],
            "jsonld_scripts": build_jsonld_scripts(
                request,
                path=path,
                title=hub["seo_title"],
                description=hub["seo_description"],
                breadcrumbs=breadcrumbs,
            ),
            "related_tools": related_tools([tool["slug"] for tool in hub["tools"][:6]]),
        }
    )
    return templates.TemplateResponse(request, "hub.html", seo)


def _make_hub(hub_slug: str):
    async def endpoint(request: Request):
        return await _render_hub(request, hub_slug)

    return endpoint


for _slug in HUBS:
    router.add_api_route(f"/{_slug}", _make_hub(_slug), methods=["GET"], name=f"hub-{_slug}")

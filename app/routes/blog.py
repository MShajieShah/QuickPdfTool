from __future__ import annotations

from fastapi import APIRouter, HTTPException, Request

from app.seo import related_tools, static_page_seo
from app.seo.schema import absolute_url, build_jsonld_scripts
from app.services.blog import blog_index_context, load_post, list_posts
from app.web import templates

router = APIRouter(prefix="/blog")


@router.get("")
@router.get("/")
async def blog_index(request: Request):
    path = "/blog"
    seo = static_page_seo(
        request,
        title="QuickPDFTool Blog — Guides and How-Tos",
        description="Practical guides for merging, converting, compressing, securing, and editing PDF files online.",
        path=path,
    )
    seo["h1"] = "PDF tools blog"
    seo["intro"] = "Step-by-step guides and practical tips to get more from free online PDF tools."
    seo["jsonld_scripts"] = build_jsonld_scripts(
        request,
        path=path,
        title=seo["title"],
        description=seo["description"],
    )
    return templates.TemplateResponse(
        request,
        "blog/index.html",
        {**seo, **blog_index_context()},
    )


@router.get("/{slug}")
async def blog_post(request: Request, slug: str):
    post = load_post(slug)
    if post is None:
        raise HTTPException(status_code=404)

    path = f"/blog/{slug}"
    canonical = absolute_url(request, path)
    seo = static_page_seo(
        request,
        title=post.title,
        description=post.description,
        path=path,
    )
    breadcrumbs = [
        {"name": "Home", "url": absolute_url(request, "")},
        {"name": "Blog", "url": absolute_url(request, "/blog")},
        {"name": post.title, "url": canonical},
    ]
    seo.update(
        {
            "h1": post.title,
            "post": post,
            "breadcrumbs": [
                {"name": "Home", "url": "/"},
                {"name": "Blog", "url": "/blog"},
                {"name": post.title, "url": path},
            ],
            "related_tools": related_tools(post.related_tools),
            "jsonld_scripts": build_jsonld_scripts(
                request,
                path=path,
                title=post.title,
                description=post.description,
                breadcrumbs=breadcrumbs,
            ),
        }
    )
    return templates.TemplateResponse(request, "blog/post.html", seo)


def blog_paths() -> list[str]:
    return ["blog", *[f"blog/{post.slug}" for post in list_posts()]]

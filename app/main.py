from contextlib import asynccontextmanager
from datetime import date
from typing import Awaitable, Callable

from fastapi import FastAPI, Request
from fastapi.responses import Response
from fastapi.staticfiles import StaticFiles
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.config import APP_NAME, ON_VERCEL, PUBLIC_DIR
from app.routes.blog import blog_paths, router as blog_router
from app.routes.hubs import router as hubs_router
from app.routes.merge import router as merge_router
from app.routes.tools import router as tools_router
from app.seo import homepage_seo, popular_tools, static_page_seo
from app.seo.hubs import hub_slugs
from app.seo.schema import absolute_url
from app.services.cleanup import cleanup_old_jobs
from app.services.storage import ensure_upload_root
from app.tools import tool_categories, tool_paths
from app.web import templates


STATIC_PAGES = {
    "about": {
        "title": "About",
        "description": "Learn about the fast, privacy-minded QuickPDFTool website.",
        "body": "QuickPDFTool is built to make everyday document tasks quick in the browser. Files are processed in temporary randomized job folders and cleaned up automatically.",
    },
    "contact": {
        "title": "Contact",
        "description": "Contact QuickPDFTool for questions and feedback.",
        "body": "For support, feature requests, or business questions, email hello@example.com. Replace this address before launching publicly.",
    },
    "privacy-policy": {
        "title": "Privacy Policy",
        "description": "How QuickPDFTool handles uploaded files and site data.",
        "body": "Uploaded files are used only to complete the requested PDF operation. Temporary job folders are removed after successful downloads and expired files are cleaned up automatically.",
    },
    "terms-of-service": {
        "title": "Terms of Service",
        "description": "Terms for using QuickPDFTool.",
        "body": "Use QuickPDFTool only with documents you own or have permission to process. The service is provided as-is and should be tested before relying on it for critical workflows.",
    },
}


@asynccontextmanager
async def lifespan(app: FastAPI):
    cleanup_old_jobs()
    yield


def create_app() -> FastAPI:
    ensure_upload_root()
    app = FastAPI(
        title=APP_NAME,
        description="A fast, server-rendered PDF tools web app foundation.",
        version="0.2.0",
        lifespan=lifespan,
    )
    # On Vercel, files under public/ are served from the CDN. Locally (and on
    # Docker) mount them through FastAPI so /assets keeps working.
    assets_dir = PUBLIC_DIR / "assets"
    if assets_dir.is_dir() and not ON_VERCEL:
        app.mount("/assets", StaticFiles(directory=str(assets_dir)), name="assets")
    app.include_router(merge_router)
    app.include_router(tools_router)
    app.include_router(hubs_router)
    app.include_router(blog_router)

    @app.middleware("http")
    async def cleanup_on_access(
        request: Request,
        call_next: Callable[[Request], Awaitable[Response]],
    ) -> Response:
        cleanup_old_jobs()
        return await call_next(request)

    @app.get("/")
    async def homepage(request: Request):
        seo = homepage_seo(request)
        return templates.TemplateResponse(
            request,
            "index.html",
            {
                **seo,
                "tool_categories": tool_categories(),
                "popular_tools": popular_tools(seo.get("popular_slugs")),
            },
        )

    @app.get("/robots.txt", include_in_schema=False)
    async def robots(request: Request) -> Response:
        sitemap = absolute_url(request, "/sitemap.xml")
        body = f"""User-agent: *
Allow: /

Sitemap: {sitemap}
"""
        return Response(content=body, media_type="text/plain")

    @app.get("/sitemap.xml", include_in_schema=False)
    async def sitemap(request: Request) -> Response:
        today = date.today().isoformat()
        entries = [
            ("", "1.0", "daily"),
            *[(path, "0.8", "weekly") for path in tool_paths()],
            *[(path, "0.7", "weekly") for path in hub_slugs()],
            *[(path, "0.6", "weekly") for path in blog_paths()],
            *[(slug, "0.4", "monthly") for slug in STATIC_PAGES.keys()],
        ]
        base_url = str(request.base_url).rstrip("/")
        urls = "\n".join(
            (
                "  <url>\n"
                f"    <loc>{base_url}/{path}</loc>\n"
                f"    <lastmod>{today}</lastmod>\n"
                f"    <changefreq>{changefreq}</changefreq>\n"
                f"    <priority>{priority}</priority>\n"
                "  </url>"
            )
            for path, priority, changefreq in entries
        )
        body = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{urls}
</urlset>
"""
        return Response(content=body, media_type="application/xml")

    @app.get("/{slug}", include_in_schema=False)
    async def static_page(request: Request, slug: str):
        page = STATIC_PAGES.get(slug)
        if page is None:
            raise StarletteHTTPException(status_code=404)

        seo = static_page_seo(
            request,
            title=page["title"],
            description=page["description"],
            path=f"/{slug}",
        )
        return templates.TemplateResponse(
            request,
            "static_page.html",
            {
                **seo,
                "page": page,
            },
        )

    @app.exception_handler(404)
    async def not_found(request: Request, exc: StarletteHTTPException):
        seo = static_page_seo(
            request,
            title="Page Not Found",
            description="The requested page could not be found.",
            path=request.url.path,
        )
        return templates.TemplateResponse(
            request,
            "404.html",
            seo,
            status_code=404,
        )

    return app


app = create_app()

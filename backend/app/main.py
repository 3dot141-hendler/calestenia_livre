"""Shell leve FastAPI: ciclo de vida, montagem de rotas /api/v1/* e frontend estático."""

import re
import sys
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parent.parent
if __name__ == "__main__" and str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from fastapi import FastAPI  # noqa: E402
from fastapi.middleware.cors import CORSMiddleware  # noqa: E402
from fastapi.responses import HTMLResponse  # noqa: E402
from fastapi.staticfiles import StaticFiles  # noqa: E402

from app.core.config import settings  # noqa: E402
from app.core.database import init_database  # noqa: E402
from app.core.health import router as health_router  # noqa: E402
from app.modules.exercicios.router import router as exercicios_router  # noqa: E402
from app.modules.sessoes.router import router as sessoes_router  # noqa: E402
from app.modules.treinos.router import router as treinos_router  # noqa: E402

ASSET_ATTR_RE = re.compile(r'(href|src)="(/assets/[^"?]+)"')


def _inject_cache_busting(html: str, frontend_dir: Path) -> str:
    """Anexa ?v={mtime} a cada asset local referenciado no index.html."""

    def _replace(match: re.Match[str]) -> str:
        attr, web_path = match.group(1), match.group(2)
        disk_path = frontend_dir / web_path.lstrip("/")
        version = int(disk_path.stat().st_mtime) if disk_path.exists() else 1
        return f'{attr}="{web_path}?v={version}"'

    return ASSET_ATTR_RE.sub(_replace, html)


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
    """Inicializa o banco SQLite WAL e seeds idempotentes ao subir a API."""
    init_database()
    yield


def create_app() -> FastAPI:
    """Factory do aplicativo FastAPI para execução local, Docker e testes."""
    application = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        lifespan=lifespan,
    )

    application.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origin_list,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    application.include_router(health_router)
    application.include_router(exercicios_router)
    application.include_router(treinos_router)
    application.include_router(sessoes_router)

    frontend_dir = settings.frontend_dir
    assets_dir = frontend_dir / "assets"
    partials_dir = frontend_dir / "partials"

    if assets_dir.exists():
        application.mount("/assets", StaticFiles(directory=str(assets_dir)), name="assets")
    if partials_dir.exists():
        application.mount("/partials", StaticFiles(directory=str(partials_dir)), name="partials")

    @application.get("/", response_class=HTMLResponse, include_in_schema=False)
    def serve_index() -> HTMLResponse:
        index_file = frontend_dir / "index.html"
        if not index_file.exists():
            return HTMLResponse("<h1>Frontend ainda não disponível</h1>", status_code=404)
        raw_html = index_file.read_text(encoding="utf-8")
        return HTMLResponse(_inject_cache_busting(raw_html, frontend_dir))

    return application


app = create_app()


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=True,
        app_dir=str(BACKEND_DIR),
    )

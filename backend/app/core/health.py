"""Rota de healthcheck para monitoramento local e Docker ARM64."""

from fastapi import APIRouter

from app.core.config import settings
from app.core.database import db_session

router = APIRouter(prefix="/api/v1", tags=["Health"])


@router.get("/health")
def healthcheck() -> dict[str, str]:
    """Verifica disponibilidade da API e conectividade com o SQLite WAL."""
    with db_session() as conn:
        journal_mode = conn.execute("PRAGMA journal_mode;").fetchone()[0]

    return {
        "status": "ok",
        "app": settings.app_name,
        "version": settings.app_version,
        "database_mode": str(journal_mode),
    }

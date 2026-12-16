"""Serviço de domínio para gerenciamento de sessões e histórico semanal."""

from app.core.database import db_session
from app.modules.sessoes.repository import create_session, get_tracker_summary, list_sessions
from app.modules.sessoes.schemas import SessionCreate, SessionOut, TrackerSummaryOut


def record_session(payload: SessionCreate) -> SessionOut:
    """Persiste uma sessão concluída no SQLite."""
    with db_session() as conn:
        return create_session(conn, payload)


def fetch_recent_sessions(limit: int = 30) -> list[SessionOut]:
    """Retorna as sessões mais recentes."""
    with db_session() as conn:
        return list_sessions(conn, limit=limit)


def fetch_tracker_summary() -> TrackerSummaryOut:
    """Retorna os indicadores do rastreador semanal (total, último, próximo)."""
    with db_session() as conn:
        return get_tracker_summary(conn)

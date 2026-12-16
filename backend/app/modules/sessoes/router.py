"""Rotas REST para histórico de sessões e rastreador semanal (/api/v1/sessoes)."""

from fastapi import APIRouter, Query

from app.modules.sessoes.schemas import SessionCreate, SessionOut, TrackerSummaryOut
from app.modules.sessoes.service import (
    fetch_recent_sessions,
    fetch_tracker_summary,
    record_session,
)

router = APIRouter(prefix="/api/v1/sessoes", tags=["Sessões"])


@router.get("", response_model=list[SessionOut], response_model_by_alias=True)
def get_sessions(limit: int = Query(default=30, ge=1, le=200)) -> list[SessionOut]:
    """Lista sessões concluídas mais recentes."""
    return fetch_recent_sessions(limit=limit)


@router.post("", response_model=SessionOut, response_model_by_alias=True, status_code=201)
def post_session(payload: SessionCreate) -> SessionOut:
    """Registra uma nova sessão concluída."""
    return record_session(payload)


@router.get("/resumo", response_model=TrackerSummaryOut, response_model_by_alias=True)
def get_summary() -> TrackerSummaryOut:
    """Retorna total de treinos, último treino A/B e sugestão do próximo."""
    return fetch_tracker_summary()

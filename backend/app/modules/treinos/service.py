"""Serviço orquestrador que conecta o catálogo SQLite ao motor puro de treinos."""

from app.core.database import db_session
from app.modules.exercicios.repository import get_catalog_grouped
from app.modules.treinos.engine import build_workout_plan
from app.modules.treinos.schemas import WorkoutBuildRequest, WorkoutPlanOut


def generate_workout_plan(request: WorkoutBuildRequest) -> WorkoutPlanOut:
    """Carrega catálogo do repositório e delega montagem ao motor puro."""
    with db_session() as conn:
        catalog = get_catalog_grouped(conn)
    return build_workout_plan(catalog, request)

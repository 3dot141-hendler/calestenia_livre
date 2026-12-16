"""Rotas REST para o catálogo de exercícios (/api/v1/exercicios)."""

from fastapi import APIRouter, HTTPException, Query

from app.core.database import db_session
from app.modules.exercicios.repository import (
    get_catalog_grouped,
    get_exercise_by_id,
    list_exercises,
)
from app.modules.exercicios.schemas import BlockKey, ExerciseCatalogOut, ExerciseOut

router = APIRouter(prefix="/api/v1/exercicios", tags=["Exercícios"])


@router.get("", response_model=list[ExerciseOut], response_model_by_alias=True)
def get_exercises(block: BlockKey | None = Query(default=None)) -> list[ExerciseOut]:
    """Lista todos os exercícios ou filtra por bloco (warmup, circuitA, circuitB, cooldown)."""
    with db_session() as conn:
        return list_exercises(conn, block_key=block)


@router.get("/catalogo", response_model=ExerciseCatalogOut, response_model_by_alias=True)
def get_catalog() -> ExerciseCatalogOut:
    """Retorna o catálogo agrupado por bloco para carregamento inicial do frontend."""
    with db_session() as conn:
        return get_catalog_grouped(conn)


@router.get("/{exercise_id}", response_model=ExerciseOut, response_model_by_alias=True)
def get_exercise(exercise_id: str) -> ExerciseOut:
    """Retorna detalhes de um exercício específico pelo ID."""
    with db_session() as conn:
        exercise = get_exercise_by_id(conn, exercise_id)
    if not exercise:
        raise HTTPException(status_code=404, detail=f"Exercício '{exercise_id}' não encontrado.")
    return exercise

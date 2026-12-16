"""Rotas REST para montagem de circuitos (/api/v1/treinos)."""

from fastapi import APIRouter

from app.modules.treinos.schemas import WorkoutBuildRequest, WorkoutPlanOut
from app.modules.treinos.service import generate_workout_plan

router = APIRouter(prefix="/api/v1/treinos", tags=["Treinos"])


@router.post("/montar", response_model=WorkoutPlanOut, response_model_by_alias=True)
def post_build_workout(payload: WorkoutBuildRequest) -> WorkoutPlanOut:
    """Monta a fila de exercícios para o modo e configurações informados."""
    return generate_workout_plan(payload)

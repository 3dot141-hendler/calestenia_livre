"""Schemas Pydantic v2 para montagem de circuitos de treino."""

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from app.modules.exercicios.schemas import ExerciseOut

WorkoutMode = Literal["fullA", "fullB", "warmup", "circuitA", "circuitB", "cooldown"]


class WorkoutBuildRequest(BaseModel):
    """Parâmetros de configuração para montar a fila de passos de um treino."""

    model_config = ConfigDict(populate_by_name=True)

    mode: WorkoutMode = "fullA"
    rounds: int = Field(default=3, ge=1, le=5)
    rest_time: int = Field(default=35, alias="restTime", ge=10, le=180)
    plank_time: int = Field(default=25, alias="plankTime", ge=10, le=120)
    round_rest_time: int = Field(default=90, alias="roundRestTime", ge=30, le=180)


class WorkoutStepOut(ExerciseOut):
    """Passo individual de um treino já com duração resolvida, volta e descanso."""

    round_num: int | None = Field(default=None, alias="roundNum")
    total_rounds: int | None = Field(default=None, alias="totalRounds")
    rest_after: int = Field(default=0, alias="restAfter")


class WorkoutPlanOut(BaseModel):
    """Plano completo pronto para execução no workout-runner do frontend."""

    model_config = ConfigDict(populate_by_name=True)

    mode: WorkoutMode
    session_tag: str = Field(alias="sessionTag")
    total_steps: int = Field(alias="totalSteps")
    steps: list[WorkoutStepOut]

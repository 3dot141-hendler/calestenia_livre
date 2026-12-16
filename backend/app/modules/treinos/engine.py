"""Motor puro de montagem de circuitos de treino (sem acesso direto ao banco)."""

from app.modules.exercicios.schemas import ExerciseCatalogOut, ExerciseOut
from app.modules.treinos.schemas import (
    WorkoutBuildRequest,
    WorkoutMode,
    WorkoutPlanOut,
    WorkoutStepOut,
)

SESSION_TAG_MAP: dict[WorkoutMode, str] = {
    "fullA": "A",
    "fullB": "B",
    "circuitA": "A",
    "circuitB": "B",
    "warmup": "Aquec.",
    "cooldown": "Along.",
}


def _resolve_duration(exercise: ExerciseOut, config: WorkoutBuildRequest) -> int | None:
    """Resolve duração dinâmica (ex.: plankTime) mantendo compatibilidade com o MVP."""
    if exercise.duration_key == "plankTime":
        return config.plank_time
    return exercise.duration


def _append_block(
    steps: list[WorkoutStepOut],
    exercises: list[ExerciseOut],
    config: WorkoutBuildRequest,
    round_num: int | None = None,
    total_rounds: int | None = None,
    with_rest: bool = False,
) -> None:
    """Anexa um bloco de exercícios com cálculo fiel dos descansos."""
    total_in_block = len(exercises)
    for idx, exercise in enumerate(exercises):
        is_last_in_round = idx == total_in_block - 1
        is_last_round = total_rounds is None or round_num == total_rounds

        rest_after = 0
        if with_rest:
            if not is_last_in_round:
                rest_after = config.rest_time
            elif not is_last_round:
                rest_after = config.round_rest_time

        payload = exercise.model_dump(by_alias=True)
        payload["duration"] = _resolve_duration(exercise, config)
        payload["roundNum"] = round_num
        payload["totalRounds"] = total_rounds
        payload["restAfter"] = rest_after
        steps.append(WorkoutStepOut.model_validate(payload))


def build_workout_plan(
    catalog: ExerciseCatalogOut,
    config: WorkoutBuildRequest,
) -> WorkoutPlanOut:
    """Monta a fila ordenada de passos de treino com base no catálogo e parâmetros."""
    steps: list[WorkoutStepOut] = []
    mode = config.mode

    if mode in ("fullA", "warmup"):
        _append_block(steps, catalog.warmup, config)

    if mode in ("fullA", "circuitA"):
        for round_num in range(1, config.rounds + 1):
            _append_block(
                steps,
                catalog.circuitA,
                config,
                round_num=round_num,
                total_rounds=config.rounds,
                with_rest=True,
            )

    if mode in ("fullB", "circuitB"):
        if mode == "fullB":
            _append_block(steps, catalog.warmup, config)
        for round_num in range(1, config.rounds + 1):
            _append_block(
                steps,
                catalog.circuitB,
                config,
                round_num=round_num,
                total_rounds=config.rounds,
                with_rest=True,
            )

    if mode in ("fullA", "fullB", "cooldown"):
        _append_block(steps, catalog.cooldown, config)

    return WorkoutPlanOut(
        mode=mode,
        sessionTag=SESSION_TAG_MAP[mode],
        totalSteps=len(steps),
        steps=steps,
    )

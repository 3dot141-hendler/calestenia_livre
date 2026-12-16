"""Testes unitários do motor puro de treinos e integração da rota /api/v1/treinos/montar."""

from app.modules.exercicios.schemas import ExerciseCatalogOut, ExerciseOut
from app.modules.exercicios.seed_data import SEED_EXERCISES
from app.modules.treinos.engine import build_workout_plan
from app.modules.treinos.schemas import WorkoutBuildRequest
from fastapi.testclient import TestClient


def _build_in_memory_catalog() -> ExerciseCatalogOut:
    """Constrói o catálogo diretamente em memória (sem SQLite) para testar o motor puro."""
    grouped: dict[str, list[ExerciseOut]] = {
        "warmup": [],
        "circuitA": [],
        "circuitB": [],
        "cooldown": [],
    }
    for raw in SEED_EXERCISES:
        ex = ExerciseOut(
            id=raw["id"],
            blockKey=raw["block_key"],
            blockName=raw["block_name"],
            sortOrder=raw["sort_order"],
            name=raw["name"],
            type=raw["type"],
            duration=raw.get("duration"),
            durationKey=raw.get("duration_key"),
            reps=raw.get("reps"),
            unilateral=bool(raw.get("unilateral", False)),
            sideLabel=raw.get("side_label"),
            targetLabel=raw["target_label"],
            execution=raw["execution"],
            breathing=raw["breathing"],
            errors=raw["errors"],
            prepSpeech=raw["prep_speech"],
            midCue=raw.get("mid_cue"),
            splits=raw.get("splits"),
            svgPath=f"/assets/svg/{raw['id']}.svg",
        )
        grouped[ex.block_key].append(ex)
    return ExerciseCatalogOut(**grouped)


def test_pure_engine_full_a_rounds_and_rests() -> None:
    catalog = _build_in_memory_catalog()
    req = WorkoutBuildRequest(mode="fullA", rounds=3, restTime=40, plankTime=30)
    plan = build_workout_plan(catalog, req)

    # 4 warmup + (3 * 5 circuitA) + 4 cooldown = 23 passos
    assert plan.session_tag == "A"
    assert plan.total_steps == 23

    # Warmup sem descanso
    assert all(step.rest_after == 0 for step in plan.steps[:4])

    # Circuito A volta 1 (índices 4..8): 40s entre exercícios e 90s ao fim da volta 1
    assert [step.rest_after for step in plan.steps[4:9]] == [40, 40, 40, 40, 90]

    # Circuito A última volta (índices 14..18): 0s após o último exercício antes do alongamento
    assert [step.rest_after for step in plan.steps[14:19]] == [40, 40, 40, 40, 0]

    # Duração dinâmica da prancha aplicada corretamente
    plank_steps = [s for s in plan.steps if s.id == "prancha_joelhos"]
    assert len(plank_steps) == 3
    assert all(s.duration == 30 for s in plank_steps)


def test_pure_engine_quick_blocks() -> None:
    catalog = _build_in_memory_catalog()

    warmup = build_workout_plan(catalog, WorkoutBuildRequest(mode="warmup"))
    assert warmup.session_tag == "Aquec."
    assert warmup.total_steps == 4

    cooldown = build_workout_plan(catalog, WorkoutBuildRequest(mode="cooldown"))
    assert cooldown.session_tag == "Along."
    assert cooldown.total_steps == 4

    circuit_b_req = WorkoutBuildRequest(mode="circuitB", rounds=2, plankTime=20)
    circuit_b = build_workout_plan(catalog, circuit_b_req)
    assert circuit_b.session_tag == "B"
    assert circuit_b.total_steps == 10
    escaladores = [s for s in circuit_b.steps if s.id == "escalador_elevado"]
    assert all(s.duration == 20 for s in escaladores)


def test_api_build_workout_endpoint(client: TestClient) -> None:
    response = client.post(
        "/api/v1/treinos/montar",
        json={"mode": "fullB", "rounds": 2, "restTime": 35, "plankTime": 25},
    )
    assert response.status_code == 200
    body = response.json()
    # 4 warmup + (2 * 5 circuitB) + 4 cooldown = 18 passos
    assert body["sessionTag"] == "B"
    assert body["totalSteps"] == 18
    assert len(body["steps"]) == 18

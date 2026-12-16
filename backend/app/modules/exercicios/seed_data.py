"""Agregador dos 18 exercícios oficiais do catálogo Calistenia Livre."""

from typing import Any

from app.modules.exercicios.seed_circuits import CIRCUIT_A_EXERCISES, CIRCUIT_B_EXERCISES
from app.modules.exercicios.seed_mobility import COOLDOWN_EXERCISES, WARMUP_EXERCISES

SEED_EXERCISES: list[dict[str, Any]] = [
    *WARMUP_EXERCISES,
    *CIRCUIT_A_EXERCISES,
    *CIRCUIT_B_EXERCISES,
    *COOLDOWN_EXERCISES,
]

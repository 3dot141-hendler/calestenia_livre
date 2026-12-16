"""Repositório SQLite para consulta e seed idempotente dos exercícios."""

import json
import sqlite3

from app.modules.exercicios.schemas import BlockKey, ExerciseCatalogOut, ExerciseOut, ExerciseSplit
from app.modules.exercicios.seed_data import SEED_EXERCISES


def _row_to_exercise(row: sqlite3.Row) -> ExerciseOut:
    """Converte uma linha SQLite em DTO Pydantic tipado."""
    side_label = json.loads(row["side_label_json"]) if row["side_label_json"] else None
    raw_splits = json.loads(row["splits_json"]) if row["splits_json"] else None
    splits = [ExerciseSplit.model_validate(item) for item in raw_splits] if raw_splits else None

    return ExerciseOut(
        id=row["id"],
        blockKey=row["block_key"],
        blockName=row["block_name"],
        sortOrder=row["sort_order"],
        name=row["name"],
        type=row["type"],
        duration=row["duration"],
        durationKey=row["duration_key"],
        reps=row["reps"],
        unilateral=bool(row["unilateral"]),
        sideLabel=side_label,
        targetLabel=row["target_label"],
        execution=row["execution"],
        breathing=row["breathing"],
        errors=row["errors"],
        prepSpeech=row["prep_speech"],
        midCue=row["mid_cue"],
        splits=splits,
        svgPath=row["svg_path"],
    )


def seed_exercises_if_empty(conn: sqlite3.Connection) -> int:
    """Insere os 18 exercícios do MVP caso a tabela ainda esteja vazia."""
    count = conn.execute("SELECT COUNT(*) FROM exercicios").fetchone()[0]
    if count > 0:
        return 0

    rows = [
        (
            ex["id"],
            ex["block_key"],
            ex["block_name"],
            ex["sort_order"],
            ex["name"],
            ex["type"],
            ex.get("duration"),
            ex.get("duration_key"),
            ex.get("reps"),
            int(bool(ex.get("unilateral", False))),
            json.dumps(ex["side_label"], ensure_ascii=False) if ex.get("side_label") else None,
            ex["target_label"],
            ex["execution"],
            ex["breathing"],
            ex["errors"],
            ex["prep_speech"],
            ex.get("mid_cue"),
            json.dumps(ex["splits"], ensure_ascii=False) if ex.get("splits") else None,
            f"/assets/svg/{ex['id']}.svg",
        )
        for ex in SEED_EXERCISES
    ]

    conn.executemany(
        """
        INSERT INTO exercicios (
            id, block_key, block_name, sort_order, name, type,
            duration, duration_key, reps, unilateral, side_label_json,
            target_label, execution, breathing, errors, prep_speech,
            mid_cue, splits_json, svg_path
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        rows,
    )
    return len(rows)


def list_exercises(
    conn: sqlite3.Connection,
    block_key: BlockKey | None = None,
) -> list[ExerciseOut]:
    """Lista exercícios ordenados por bloco e posição."""
    if block_key:
        rows = conn.execute(
            """
            SELECT * FROM exercicios
            WHERE block_key = ?
            ORDER BY sort_order ASC
            """,
            (block_key,),
        ).fetchall()
    else:
        rows = conn.execute(
            """
            SELECT * FROM exercicios
            ORDER BY
                CASE block_key
                    WHEN 'warmup' THEN 1
                    WHEN 'circuitA' THEN 2
                    WHEN 'circuitB' THEN 3
                    WHEN 'cooldown' THEN 4
                    ELSE 5
                END,
                sort_order ASC
            """
        ).fetchall()
    return [_row_to_exercise(row) for row in rows]


def get_exercise_by_id(conn: sqlite3.Connection, exercise_id: str) -> ExerciseOut | None:
    """Retorna um único exercício pelo identificador."""
    row = conn.execute("SELECT * FROM exercicios WHERE id = ?", (exercise_id,)).fetchone()
    return _row_to_exercise(row) if row else None


def get_catalog_grouped(conn: sqlite3.Connection) -> ExerciseCatalogOut:
    """Agrupa o catálogo nos 4 blocos oficiais do MVP."""
    grouped: dict[str, list[ExerciseOut]] = {
        "warmup": [],
        "circuitA": [],
        "circuitB": [],
        "cooldown": [],
    }
    for item in list_exercises(conn):
        grouped[item.block_key].append(item)
    return ExerciseCatalogOut(**grouped)

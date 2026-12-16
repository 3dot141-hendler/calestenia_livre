"""Repositório SQLite para persistência e consulta de sessões concluídas."""

import sqlite3
from datetime import UTC, datetime
from uuid import uuid4

from app.modules.sessoes.schemas import SessionCreate, SessionOut, TrackerSummaryOut


def _row_to_session(row: sqlite3.Row) -> SessionOut:
    return SessionOut(
        id=row["id"],
        clientUuid=row["client_uuid"],
        mode=row["mode"],
        sessionTag=row["session_tag"],
        durationSeconds=row["duration_seconds"],
        completedExercises=row["completed_exercises"],
        createdAt=row["created_at"],
    )


def create_session(conn: sqlite3.Connection, payload: SessionCreate) -> SessionOut:
    """Insere uma nova sessão concluída (idempotente por client_uuid se informado)."""
    client_uuid = payload.client_uuid or str(uuid4())
    existing = conn.execute(
        "SELECT * FROM sessoes WHERE client_uuid = ?",
        (client_uuid,),
    ).fetchone()
    if existing:
        return _row_to_session(existing)

    created_at = datetime.now(UTC).isoformat()
    cursor = conn.execute(
        """
        INSERT INTO sessoes (
            client_uuid, mode, session_tag, duration_seconds, completed_exercises, created_at
        ) VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            client_uuid,
            payload.mode,
            payload.session_tag,
            payload.duration_seconds,
            payload.completed_exercises,
            created_at,
        ),
    )
    row = conn.execute("SELECT * FROM sessoes WHERE id = ?", (cursor.lastrowid,)).fetchone()
    return _row_to_session(row)


def list_sessions(conn: sqlite3.Connection, limit: int = 30) -> list[SessionOut]:
    """Lista as sessões mais recentes."""
    rows = conn.execute(
        "SELECT * FROM sessoes ORDER BY id DESC LIMIT ?",
        (limit,),
    ).fetchall()
    return [_row_to_session(row) for row in rows]


def get_tracker_summary(conn: sqlite3.Connection) -> TrackerSummaryOut:
    """Calcula total de treinos, último treino A/B e próximo sugerido."""
    total = int(conn.execute("SELECT COUNT(*) FROM sessoes").fetchone()[0])
    last_ab_row = conn.execute(
        """
        SELECT session_tag FROM sessoes
        WHERE session_tag IN ('A', 'B')
        ORDER BY id DESC
        LIMIT 1
        """
    ).fetchone()
    last_tag = str(last_ab_row["session_tag"]) if last_ab_row else None
    next_suggested = "B" if last_tag == "A" else "A"
    return TrackerSummaryOut(total=total, last=last_tag, nextSuggested=next_suggested)

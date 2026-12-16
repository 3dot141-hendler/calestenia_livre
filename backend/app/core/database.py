"""Gerenciamento de conexões SQLite em modo WAL e inicialização de schemas."""

import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

from app.core.config import settings

MODULES_DIR = Path(__file__).resolve().parent.parent / "modules"


def get_connection(db_path: Path | None = None) -> sqlite3.Connection:
    """Abre conexão SQLite com modo WAL e chaves estrangeiras ativadas."""
    target = db_path or settings.resolved_db_path
    target.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(str(target), check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA synchronous=NORMAL;")
    conn.execute("PRAGMA foreign_keys=ON;")
    return conn


@contextmanager
def db_session(db_path: Path | None = None) -> Iterator[sqlite3.Connection]:
    """Context manager transacional para operações em repositórios."""
    conn = get_connection(db_path)
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_database(db_path: Path | None = None) -> None:
    """Executa todos os arquivos schema.sql dos módulos e aplica seeds idempotentes."""
    schema_files = sorted(MODULES_DIR.glob("*/schema.sql"))
    with db_session(db_path) as conn:
        for schema_file in schema_files:
            conn.executescript(schema_file.read_text(encoding="utf-8"))

    # Seed idempotente do catálogo inicial de 18 exercícios do MVP
    from app.modules.exercicios.repository import seed_exercises_if_empty

    with db_session(db_path) as conn:
        seed_exercises_if_empty(conn)

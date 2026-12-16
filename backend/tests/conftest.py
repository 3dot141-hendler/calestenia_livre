"""Fixtures compartilhadas para testes isolados em SQLite WAL temporário."""

from collections.abc import Iterator
from pathlib import Path

import pytest
from app.core.config import settings
from app.main import create_app
from fastapi.testclient import TestClient


@pytest.fixture()
def client(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Iterator[TestClient]:
    """Cria uma instância isolada do app FastAPI com banco SQLite temporário."""
    db_file = tmp_path / "test_calistenia.db"
    monkeypatch.setattr(settings, "database_path", str(db_file))
    application = create_app()
    with TestClient(application) as test_client:
        yield test_client

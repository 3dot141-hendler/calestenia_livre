"""Testes de saúde da API e entrega do frontend estático com cache-busting."""

from fastapi.testclient import TestClient


def test_healthcheck_returns_wal_mode(client: TestClient) -> None:
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["database_mode"].lower() == "wal"


def test_root_serves_index_with_cache_busting(client: TestClient) -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    assert "/assets/css/tokens.css?v=" in response.text
    assert "/assets/js/app.js?v=" in response.text


def test_static_partials_and_svg_are_accessible(client: TestClient) -> None:
    for path in (
        "/partials/home.html",
        "/partials/workout.html",
        "/partials/summary.html",
        "/partials/deck-modal.html",
        "/assets/svg/rotacao_ombros.svg",
    ):
        response = client.get(path)
        assert response.status_code == 200, f"Falha ao acessar {path}"

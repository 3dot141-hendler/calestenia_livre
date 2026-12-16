"""Testes do catálogo de 18 exercícios e verificação de integridade dos SVGs."""

from fastapi.testclient import TestClient


def test_list_all_18_exercises(client: TestClient) -> None:
    response = client.get("/api/v1/exercicios")
    assert response.status_code == 200
    items = response.json()
    assert len(items) == 18


def test_catalog_grouped_counts_match_legacy(client: TestClient) -> None:
    response = client.get("/api/v1/exercicios/catalogo")
    assert response.status_code == 200
    catalog = response.json()

    assert len(catalog["warmup"]) == 4
    assert len(catalog["circuitA"]) == 5
    assert len(catalog["circuitB"]) == 5
    assert len(catalog["cooldown"]) == 4

    # Todos os 18 SVGs referenciados existem e são servidos com 200
    for block_items in catalog.values():
        for ex in block_items:
            svg_resp = client.get(ex["svgPath"])
            assert svg_resp.status_code == 200, f"SVG ausente: {ex['svgPath']}"
            assert "<svg" in svg_resp.text


def test_filter_exercises_by_block(client: TestClient) -> None:
    response = client.get("/api/v1/exercicios?block=circuitB")
    assert response.status_code == 200
    items = response.json()
    assert len(items) == 5
    assert all(item["blockKey"] == "circuitB" for item in items)


def test_get_single_exercise_and_not_found(client: TestClient) -> None:
    ok_resp = client.get("/api/v1/exercicios/prancha_joelhos")
    assert ok_resp.status_code == 200
    assert ok_resp.json()["durationKey"] == "plankTime"

    missing_resp = client.get("/api/v1/exercicios/inexistente")
    assert missing_resp.status_code == 404

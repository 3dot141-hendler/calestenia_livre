"""Testes de registro de sessões concluídas e alternância A/B do rastreador."""

from fastapi.testclient import TestClient


def test_sessions_lifecycle_and_ab_alternation(client: TestClient) -> None:
    # Estado inicial sem treinos
    initial = client.get("/api/v1/sessoes/resumo").json()
    assert initial == {"total": 0, "last": None, "nextSuggested": "A"}

    # Registra Treino A (com clientUuid para testar idempotência)
    payload_a = {
        "clientUuid": "sess-001",
        "mode": "fullA",
        "sessionTag": "A",
        "durationSeconds": 1820,
        "completedExercises": 23,
    }
    resp_a = client.post("/api/v1/sessoes", json=payload_a)
    assert resp_a.status_code == 201
    created_id = resp_a.json()["id"]

    # Reenvio com o mesmo clientUuid não duplica registro
    dup_resp = client.post("/api/v1/sessoes", json=payload_a)
    assert dup_resp.status_code == 201
    assert dup_resp.json()["id"] == created_id

    summary_after_a = client.get("/api/v1/sessoes/resumo").json()
    assert summary_after_a == {"total": 1, "last": "A", "nextSuggested": "B"}

    # Bloco avulso (Aquec.) aumenta total, mas mantém último A/B como 'A'
    client.post(
        "/api/v1/sessoes",
        json={
            "mode": "warmup",
            "sessionTag": "Aquec.",
            "durationSeconds": 300,
            "completedExercises": 4,
        },
    )
    summary_after_warmup = client.get("/api/v1/sessoes/resumo").json()
    assert summary_after_warmup == {"total": 2, "last": "A", "nextSuggested": "B"}

    # Registra Treino B -> sugestão volta para A
    client.post(
        "/api/v1/sessoes",
        json={
            "mode": "fullB",
            "sessionTag": "B",
            "durationSeconds": 1790,
            "completedExercises": 23,
        },
    )
    summary_after_b = client.get("/api/v1/sessoes/resumo").json()
    assert summary_after_b == {"total": 3, "last": "B", "nextSuggested": "A"}

    sessions = client.get("/api/v1/sessoes").json()
    assert len(sessions) == 3

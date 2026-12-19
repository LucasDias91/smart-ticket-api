from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_reports_embedded_model() -> None:
    response = client.get("/api/health")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["modelo_carregado"] is True
    assert body["fonte"] == "model"


def test_classify_returns_category_for_card_ticket() -> None:
    response = client.post(
        "/api/classify",
        json={"texto": "Não reconheço essa compra no meu cartão de crédito."},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["categoria"] == "Cartão de crédito / Cartão pré-pago"
    assert body["fonte"] == "model"
    assert body["aviso"]


def test_classify_rejects_short_text() -> None:
    response = client.post("/api/classify", json={"texto": "oi"})
    assert response.status_code == 422

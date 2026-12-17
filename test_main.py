
import pytest
from fastapi.testclient import TestClient

from main import app


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_predict_billing(client):
    response = client.post(
        "/predict",
        json={"text": "I was charged twice"}
    )

    assert response.status_code == 200
    assert response.json() == {
        "category": "Billing",
        "priority": "High",
        "confidence": 0.93
    }


def test_predict_login(client):
    response = client.post(
        "/predict",
        json={"text": "I cannot login to my account"}
    )

    assert response.status_code == 200
    assert response.json()["category"] == "Technical Support"


def test_empty_text(client):
    response = client.post(
        "/predict",
        json={"text": ""}
    )

    assert response.status_code == 422


def test_predict_batch(client):
    response = client.post(
        "/predict-batch",
        json=[
            {"text": "I was charged twice"},
            {"text": "I cannot login"}
        ]
    )

    assert response.status_code == 200
    assert len(response.json()) == 2

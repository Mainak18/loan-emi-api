import pytest
from fastapi.testclient import TestClient

from app.main import app, calculate_emi

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_emi_known_value():
    # 1,00,000 at 12% for 12 months -> EMI of 8,884.88
    assert calculate_emi(100000, 12, 12) == 8884.88


def test_emi_zero_interest():
    assert calculate_emi(12000, 0, 12) == 1000.0


@pytest.mark.parametrize(
    "principal, rate, months",
    [(0, 12, 12), (100000, -1, 12), (100000, 12, 0)],
)
def test_emi_invalid_input(principal, rate, months):
    with pytest.raises(ValueError):
        calculate_emi(principal, rate, months)


def test_emi_endpoint():
    response = client.get("/emi", params={"principal": 100000, "annual_rate": 12, "months": 12})
    assert response.status_code == 200
    body = response.json()
    assert body["emi"] == 8884.88
    assert body["total_payable"] == 106618.56
    assert body["total_interest"] == 6618.56


def test_emi_endpoint_rejects_bad_input():
    response = client.get("/emi", params={"principal": -5, "annual_rate": 12, "months": 12})
    assert response.status_code == 422

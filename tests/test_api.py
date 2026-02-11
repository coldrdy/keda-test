import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

VALID_PAYLOAD = {
    "customer_name": "John Doe",
    "guide_name": "Bali Explorer",
    "date": "2026-04-05",
    "price": 150.00,
    "currency": "USD",
}


class TestGenerateInvoiceEndpoint:
    def test_valid_request_returns_200(self):
        response = client.post("/generate-invoice", json=VALID_PAYLOAD)
        assert response.status_code == 200

    def test_valid_request_returns_pdf_content_type(self):
        response = client.post("/generate-invoice", json=VALID_PAYLOAD)
        assert response.headers["content-type"] == "application/pdf"

    def test_valid_request_has_content_disposition(self):
        response = client.post("/generate-invoice", json=VALID_PAYLOAD)
        assert "content-disposition" in response.headers
        assert "attachment" in response.headers["content-disposition"]
        assert ".pdf" in response.headers["content-disposition"]

    def test_valid_request_returns_pdf_bytes(self):
        response = client.post("/generate-invoice", json=VALID_PAYLOAD)
        assert response.content[:5] == b"%PDF-"

    def test_missing_field_returns_422(self):
        incomplete = {"customer_name": "John Doe", "guide_name": "Bali Explorer"}
        response = client.post("/generate-invoice", json=incomplete)
        assert response.status_code == 422

    def test_invalid_price_returns_422(self):
        bad_price = {**VALID_PAYLOAD, "price": -10}
        response = client.post("/generate-invoice", json=bad_price)
        assert response.status_code == 422

    def test_invalid_date_returns_422(self):
        bad_date = {**VALID_PAYLOAD, "date": "not-a-date"}
        response = client.post("/generate-invoice", json=bad_date)
        assert response.status_code == 422

    def test_empty_body_returns_422(self):
        response = client.post("/generate-invoice", json={})
        assert response.status_code == 422

    def test_no_body_returns_422(self):
        response = client.post("/generate-invoice")
        assert response.status_code == 422


class TestHealthEndpoint:
    def test_health_returns_200(self):
        response = client.get("/health")
        assert response.status_code == 200

    def test_health_returns_status(self):
        response = client.get("/health")
        assert response.json() == {"status": "healthy"}

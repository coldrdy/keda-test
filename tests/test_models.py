import pytest
from pydantic import ValidationError

from app.models import InvoiceRequest


class TestInvoiceRequestValid:
    def test_valid_full_payload(self):
        data = InvoiceRequest(
            customer_name="John Doe",
            guide_name="Bali Explorer",
            date="2026-04-05",
            price=150.00,
            currency="USD",
        )
        assert data.customer_name == "John Doe"
        assert data.guide_name == "Bali Explorer"
        assert data.date == "2026-04-05"
        assert data.price == 150.00
        assert data.currency == "USD"

    def test_valid_minimum_price(self):
        data = InvoiceRequest(
            customer_name="Jane",
            guide_name="Tokyo Guide",
            date="2026-01-01",
            price=0.01,
            currency="JPY",
        )
        assert data.price == 0.01

    def test_valid_large_price(self):
        data = InvoiceRequest(
            customer_name="Jane",
            guide_name="Tokyo Guide",
            date="2026-12-31",
            price=999999.99,
            currency="EUR",
        )
        assert data.price == 999999.99

    def test_valid_integer_price(self):
        data = InvoiceRequest(
            customer_name="Jane",
            guide_name="Guide",
            date="2026-06-15",
            price=100,
            currency="GBP",
        )
        assert data.price == 100.0


class TestInvoiceRequestInvalid:
    def test_missing_customer_name(self):
        with pytest.raises(ValidationError):
            InvoiceRequest(
                guide_name="Bali Explorer",
                date="2026-04-05",
                price=150.00,
                currency="USD",
            )

    def test_missing_guide_name(self):
        with pytest.raises(ValidationError):
            InvoiceRequest(
                customer_name="John Doe",
                date="2026-04-05",
                price=150.00,
                currency="USD",
            )

    def test_missing_date(self):
        with pytest.raises(ValidationError):
            InvoiceRequest(
                customer_name="John Doe",
                guide_name="Bali Explorer",
                price=150.00,
                currency="USD",
            )

    def test_missing_price(self):
        with pytest.raises(ValidationError):
            InvoiceRequest(
                customer_name="John Doe",
                guide_name="Bali Explorer",
                date="2026-04-05",
                currency="USD",
            )

    def test_missing_currency(self):
        with pytest.raises(ValidationError):
            InvoiceRequest(
                customer_name="John Doe",
                guide_name="Bali Explorer",
                date="2026-04-05",
                price=150.00,
            )

    def test_zero_price(self):
        with pytest.raises(ValidationError):
            InvoiceRequest(
                customer_name="John Doe",
                guide_name="Bali Explorer",
                date="2026-04-05",
                price=0,
                currency="USD",
            )

    def test_negative_price(self):
        with pytest.raises(ValidationError):
            InvoiceRequest(
                customer_name="John Doe",
                guide_name="Bali Explorer",
                date="2026-04-05",
                price=-50.00,
                currency="USD",
            )

    def test_invalid_date_format(self):
        with pytest.raises(ValidationError):
            InvoiceRequest(
                customer_name="John Doe",
                guide_name="Bali Explorer",
                date="05/04/2026",
                price=150.00,
                currency="USD",
            )

    def test_invalid_date_value(self):
        with pytest.raises(ValidationError):
            InvoiceRequest(
                customer_name="John Doe",
                guide_name="Bali Explorer",
                date="not-a-date",
                price=150.00,
                currency="USD",
            )

    def test_empty_customer_name(self):
        with pytest.raises(ValidationError):
            InvoiceRequest(
                customer_name="",
                guide_name="Bali Explorer",
                date="2026-04-05",
                price=150.00,
                currency="USD",
            )

    def test_empty_guide_name(self):
        with pytest.raises(ValidationError):
            InvoiceRequest(
                customer_name="John Doe",
                guide_name="",
                date="2026-04-05",
                price=150.00,
                currency="USD",
            )

    def test_currency_too_short(self):
        with pytest.raises(ValidationError):
            InvoiceRequest(
                customer_name="John Doe",
                guide_name="Bali Explorer",
                date="2026-04-05",
                price=150.00,
                currency="US",
            )

    def test_currency_too_long(self):
        with pytest.raises(ValidationError):
            InvoiceRequest(
                customer_name="John Doe",
                guide_name="Bali Explorer",
                date="2026-04-05",
                price=150.00,
                currency="USDD",
            )

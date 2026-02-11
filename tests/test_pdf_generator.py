import pytest

from app.models import InvoiceRequest
from app.pdf_generator import generate_invoice_pdf


@pytest.fixture
def sample_invoice_data():
    return InvoiceRequest(
        customer_name="John Doe",
        guide_name="Bali Explorer",
        date="2026-04-05",
        price=150.00,
        currency="USD",
    )


class TestGenerateInvoicePdf:
    def test_returns_bytes(self, sample_invoice_data):
        result = generate_invoice_pdf(sample_invoice_data)
        assert isinstance(result, bytes)
        assert len(result) > 0

    def test_output_is_valid_pdf(self, sample_invoice_data):
        result = generate_invoice_pdf(sample_invoice_data)
        assert result[:5] == b"%PDF-"

    def test_contains_customer_name(self, sample_invoice_data):
        result = generate_invoice_pdf(sample_invoice_data, compress=False)
        assert b"John Doe" in result

    def test_contains_guide_name(self, sample_invoice_data):
        result = generate_invoice_pdf(sample_invoice_data, compress=False)
        assert b"Bali Explorer" in result

    def test_contains_date(self, sample_invoice_data):
        result = generate_invoice_pdf(sample_invoice_data, compress=False)
        assert b"2026-04-05" in result

    def test_contains_price(self, sample_invoice_data):
        result = generate_invoice_pdf(sample_invoice_data, compress=False)
        assert b"150.00" in result

    def test_contains_currency(self, sample_invoice_data):
        result = generate_invoice_pdf(sample_invoice_data, compress=False)
        assert b"USD" in result

    def test_contains_invoice_number(self, sample_invoice_data):
        result = generate_invoice_pdf(sample_invoice_data, compress=False)
        assert b"INV-" in result

    def test_contains_company_name(self, sample_invoice_data):
        result = generate_invoice_pdf(sample_invoice_data, compress=False)
        assert b"Guide Booker" in result

    def test_different_data_produces_different_pdf(self):
        data1 = InvoiceRequest(
            customer_name="Alice",
            guide_name="Tokyo Tour",
            date="2026-01-01",
            price=200.00,
            currency="JPY",
        )
        data2 = InvoiceRequest(
            customer_name="Bob",
            guide_name="Paris Walk",
            date="2026-06-15",
            price=300.00,
            currency="EUR",
        )
        pdf1 = generate_invoice_pdf(data1, compress=False)
        pdf2 = generate_invoice_pdf(data2, compress=False)
        assert pdf1 != pdf2
        assert b"Alice" in pdf1
        assert b"Bob" in pdf2

import logging

from fastapi import FastAPI
from fastapi.responses import Response
from mangum import Mangum

from app.models import InvoiceRequest
from app.pdf_generator import generate_invoice_pdf

logger = logging.getLogger(__name__)

app = FastAPI(
    title="Guide Booker Invoice Generator",
    description="Microservice for generating professional PDF invoices",
    version="1.0.0",
)


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post(
    "/generate-invoice",
    response_class=Response,
    responses={
        200: {"content": {"application/pdf": {}}, "description": "PDF invoice file"},
        422: {"description": "Validation error"},
    },
)
def generate_invoice(data: InvoiceRequest):
    try:
        pdf_bytes = generate_invoice_pdf(data)
    except Exception as e:
        logger.error(f"PDF generation failed: {e}")
        return Response(
            content=f'{{"detail": "PDF generation failed: {e}"}}',
            status_code=500,
            media_type="application/json",
        )

    invoice_number = "invoice"
    return Response(
        content=pdf_bytes,
        media_type="application/pdf",
        headers={
            "Content-Disposition": f'attachment; filename="{invoice_number}.pdf"'
        },
    )


handler = Mangum(app)

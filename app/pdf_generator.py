import random
import string
from datetime import datetime
from io import BytesIO

from fpdf import FPDF

from app.config import (
    COMPANY_ADDRESS,
    COMPANY_EMAIL,
    COMPANY_NAME,
    COMPANY_PHONE,
)
from app.models import InvoiceRequest


def _generate_invoice_number() -> str:
    today = datetime.now().strftime("%Y%m%d")
    suffix = "".join(random.choices(string.digits, k=4))
    return f"INV-{today}-{suffix}"


def generate_invoice_pdf(data: InvoiceRequest, compress: bool = True) -> bytes:
    pdf = FPDF()
    pdf.compress = compress
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)

    # -- Header --
    invoice_number = _generate_invoice_number()
    invoice_date = datetime.now().strftime("%B %d, %Y")

    pdf.set_font("Helvetica", "B", 24)
    pdf.cell(0, 12, COMPANY_NAME, new_x="LMARGIN", new_y="NEXT")

    pdf.set_font("Helvetica", "", 9)
    pdf.set_text_color(100, 100, 100)
    pdf.cell(0, 5, COMPANY_ADDRESS, new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 5, f"{COMPANY_PHONE}  |  {COMPANY_EMAIL}", new_x="LMARGIN", new_y="NEXT")
    pdf.set_text_color(0, 0, 0)

    pdf.ln(6)

    # -- Invoice info row --
    pdf.set_font("Helvetica", "B", 14)
    pdf.cell(0, 10, "INVOICE", new_x="LMARGIN", new_y="NEXT")

    pdf.set_font("Helvetica", "", 10)
    pdf.cell(95, 6, f"Invoice No: {invoice_number}", new_x="RIGHT")
    pdf.cell(95, 6, f"Date: {invoice_date}", new_x="LMARGIN", new_y="NEXT")

    pdf.ln(4)

    # -- Divider --
    pdf.set_draw_color(200, 200, 200)
    pdf.set_line_width(0.5)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(6)

    # -- Booking details table --
    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 8, "Booking Details", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)

    label_w = 50
    value_w = 0

    rows = [
        ("Customer", data.customer_name),
        ("Guide / Tour", data.guide_name),
        ("Booking Date", data.date),
    ]

    for label, value in rows:
        pdf.set_font("Helvetica", "B", 10)
        pdf.cell(label_w, 8, label, new_x="RIGHT")
        pdf.set_font("Helvetica", "", 10)
        pdf.cell(value_w, 8, value, new_x="LMARGIN", new_y="NEXT")

    pdf.ln(6)

    # -- Divider --
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(6)

    # -- Total --
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(95, 10, "Total Amount", new_x="RIGHT")

    formatted_price = f"{data.price:,.2f}"
    pdf.set_font("Helvetica", "B", 16)
    pdf.cell(95, 10, f"{data.currency} {formatted_price}", align="R", new_x="LMARGIN", new_y="NEXT")

    pdf.ln(10)

    # -- Footer note --
    pdf.set_font("Helvetica", "I", 8)
    pdf.set_text_color(130, 130, 130)
    pdf.cell(0, 5, "Thank you for booking with Guide Booker!", align="C", new_x="LMARGIN", new_y="NEXT")

    # Output to bytes
    buffer = BytesIO()
    pdf.output(buffer)
    return buffer.getvalue()

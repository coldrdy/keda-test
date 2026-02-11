from datetime import date
from pydantic import BaseModel, Field, field_validator


class InvoiceRequest(BaseModel):
    customer_name: str = Field(
        ...,
        min_length=1,
        description="Full name of the customer",
        examples=["Umar Hadi"],
    )
    guide_name: str = Field(
        ...,
        min_length=1,
        description="Name of the booked guide/tour",
        examples=["Jogja Explorer"],
    )
    date: str = Field(
        ...,
        description="Booking date in ISO 8601 format (YYYY-MM-DD)",
        examples=["2026-04-05"],
    )
    price: float = Field(
        ...,
        gt=0,
        description="Total price, must be greater than 0",
        examples=[150.00],
    )
    currency: str = Field(
        ...,
        min_length=3,
        max_length=3,
        description="ISO 4217 currency code (3 characters)",
        examples=["IDR"],
    )

    @field_validator("date")
    @classmethod
    def validate_date_format(cls, v: str) -> str:
        try:
            date.fromisoformat(v)
        except ValueError:
            raise ValueError("Invalid date format. Use ISO 8601 (YYYY-MM-DD).")
        return v

"""Provided: the invoice schema, used both to define the tool and to validate what Claude returns."""

from __future__ import annotations

from datetime import date
from typing import Literal

from pydantic import BaseModel, Field


class LineItem(BaseModel):
    description: str
    amount: float = Field(description="Negative for discounts and credits.")


class Invoice(BaseModel):
    vendor: str = Field(description="Company that issued the invoice.")
    invoice_number: str | None = Field(description="As printed. null if the document has none: never invent one.")
    invoice_date: date | None = Field(description="ISO 8601 (YYYY-MM-DD). null if absent.")
    currency: Literal["USD", "EUR", "GBP", "other"]
    currency_other: str | None = Field(None, description="ISO 4217 code, only when currency is 'other'.")
    total: float = Field(description="Amount due, in the invoice currency.")
    po_number: str | None = Field(description="Buyer's purchase order reference. null if absent.")
    line_items: list[LineItem] = Field(default_factory=list)


INVOICE_TOOL = {
    "name": "record_invoice",
    "description": "Record the fields of one invoice. Use null for anything the document does not state.",
    "input_schema": Invoice.model_json_schema(),
}

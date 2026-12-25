"""Pydantic schemas for product creation, updates, and stock management."""

from typing import Optional

from pydantic import BaseModel, Field


class ProductCreate(BaseModel):
    """Validate incoming product creation data."""

    name: str = Field(..., min_length=2)
    description: str
    price: float = Field(..., gt=0)
    quantity: int = Field(..., ge=0)
    category: str


class ProductUpdate(BaseModel):
    """Validate optional fields for updating a product."""

    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = Field(default=None, gt=0)
    category: Optional[str] = None


class StockUpdate(BaseModel):
    """Validate product stock quantity updates."""

    quantity: int = Field(..., ge=0)

"""Pydantic schemas for customer orders and order items."""

from pydantic import BaseModel, Field


class OrderItem(BaseModel):
    """Validate an individual product and its requested quantity."""

    product_id: str
    quantity: int = Field(..., gt=0)


class OrderCreate(BaseModel):
    """Validate customer order creation data."""

    customer_name: str
    items: list[OrderItem]

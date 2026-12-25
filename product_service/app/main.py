"""Main application entry point for the product management service."""

from fastapi import FastAPI
from app.routes.products import router as product_router

app = FastAPI(
    title="E-commerce Product Management API",
    description="Product CRUD and Stock Management Service",
    version="1.0.0",
)

app.include_router(product_router)


@app.get("/")
def home():
    """Return the product service health status."""
    return {
        "service": "Product Management Service",
        "status": "Running",
        "port": 8001,
    }

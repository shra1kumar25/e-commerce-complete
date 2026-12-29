"""Main application entry point for the product management service."""

import logging

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.exceptions import ProductDatabaseError
from app.routes.products import router as product_router

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="E-commerce Product Management API",
    description="Product CRUD and Stock Management Service",
    version="1.0.0",
)


@app.exception_handler(ProductDatabaseError)
async def product_database_exception_handler(
    request: Request,
    exc: ProductDatabaseError,
):
    logger.exception("Product database operation failed: %s", exc)

    return JSONResponse(
        status_code=503,
        content={
            "error": "Database operation failed",
            "detail": "Product service is temporarily unavailable",
        },
    )


@app.exception_handler(Exception)
async def global_exception_handler(
    request: Request,
    exc: Exception,
):
    logger.exception("Unexpected error occurred: %s", exc)

    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal server error",
            "detail": "An unexpected error occurred",
        },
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

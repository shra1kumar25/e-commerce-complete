"""Main application entry point for the order management service."""

import logging

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.exceptions import OrderDatabaseError, OrderProcessingError
from app.routes.orders import router as order_router

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="E-commerce Order Management API",
    description="Customer Order Processing Service",
    version="1.0.0",
)


@app.exception_handler(OrderDatabaseError)
async def order_database_exception_handler(
    request: Request,
    exc: OrderDatabaseError,
):
    logger.exception("Order database operation failed: %s", exc)

    return JSONResponse(
        status_code=503,
        content={
            "error": "Database operation failed",
            "detail": "Order service is temporarily unavailable",
        },
    )


@app.exception_handler(OrderProcessingError)
async def order_processing_exception_handler(
    request: Request,
    exc: OrderProcessingError,
):
    logger.exception("Order processing failed: %s", exc)

    return JSONResponse(
        status_code=500,
        content={
            "error": "Order processing failed",
            "detail": "Unable to process the order",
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


app.include_router(order_router)


@app.get("/")
def home():
    """Return the order service health status."""
    return {
        "service": "Order Management Service",
        "status": "Running",
        "port": 8002,
    }

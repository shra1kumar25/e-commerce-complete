from fastapi import FastAPI
from app.routes.orders import router as order_router

app = FastAPI(
    title="E-commerce Order Management API",
    description="Customer Order Processing Service",
    version="1.0.0"
)

app.include_router(order_router)


@app.get("/")
def home():
    return {
        "service": "Order Management Service",
        "status": "Running",
        "port": 8002
    }

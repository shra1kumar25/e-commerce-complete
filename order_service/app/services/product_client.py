import httpx
from fastapi import HTTPException

import os

PRODUCT_SERVICE_URL = os.getenv(
    "PRODUCT_SERVICE_URL",
    "http://127.0.0.1:8005"
)

def get_product(product_id: str):
    try:
        response = httpx.get(
            f"{PRODUCT_SERVICE_URL}/products/{product_id}",
            timeout=5.0
        )

        if response.status_code == 404:
            raise HTTPException(
                status_code=404,
                detail="Product not found"
            )

        response.raise_for_status()
        return response.json()

    except httpx.RequestError:
        raise HTTPException(
            status_code=503,
            detail="Product Service is unavailable"
        )


def update_product_stock(product_id: str, quantity: int):
    try:
        response = httpx.patch(
            f"{PRODUCT_SERVICE_URL}/products/{product_id}/stock",
            json={"quantity": quantity},
            timeout=5.0
        )

        response.raise_for_status()
        return response.json()

    except httpx.RequestError:
        raise HTTPException(
            status_code=503,
            detail="Unable to communicate with Product Service"
        )

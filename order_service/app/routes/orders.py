"""API routes for order creation, retrieval, and cancellation."""

from bson import ObjectId
from fastapi import APIRouter, HTTPException

from app.database import orders_collection
from app.schemas import OrderCreate
from app.services.product_client import get_product, update_product_stock

router = APIRouter(prefix="/orders", tags=["Orders"])


@router.post("/")
def place_order(order: OrderCreate):
    """Validate products, deduct stock, and create a customer order."""
    order_items = []
    total_amount = 0

    # Validate all products and stock
    for item in order.items:
        product = get_product(item.product_id)

        if product["quantity"] < item.quantity:
            raise HTTPException(
                status_code=400,
                detail=f"Insufficient stock for {product['name']}",
            )

        order_items.append(
            {
                "product_id": item.product_id,
                "product_name": product["name"],
                "quantity": item.quantity,
                "price": product["price"],
            }
        )

        total_amount += product["price"] * item.quantity

    # Deduct stock
    for item in order.items:
        product = get_product(item.product_id)

        update_product_stock(
            item.product_id,
            product["quantity"] - item.quantity,
        )

    order_data = {
        "customer_name": order.customer_name,
        "items": order_items,
        "total_amount": total_amount,
        "status": "placed",
    }

    result = orders_collection.insert_one(order_data)

    return {
        "message": "Order placed successfully",
        "order_id": str(result.inserted_id),
        "total_amount": total_amount,
        "status": "placed",
    }


@router.get("/")
def get_orders():
    """Retrieve all customer orders."""
    orders = list(orders_collection.find())

    for order in orders:
        order["id"] = str(order.pop("_id"))

    return orders


@router.get("/{order_id}")
def get_order(order_id: str):
    """Retrieve a specific order using its MongoDB ID."""
    if not ObjectId.is_valid(order_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid order ID",
        )

    order = orders_collection.find_one(
        {"_id": ObjectId(order_id)}
    )

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found",
        )

    order["id"] = str(order.pop("_id"))

    return order


@router.patch("/{order_id}/cancel")
def cancel_order(order_id: str):
    """Cancel a placed order and restore its product stock."""
    if not ObjectId.is_valid(order_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid order ID",
        )

    order = orders_collection.find_one(
        {"_id": ObjectId(order_id)}
    )

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found",
        )

    if order["status"] != "placed":
        raise HTTPException(
            status_code=400,
            detail="Order is already cancelled or cannot be cancelled",
        )

    # Restore stock for each ordered product
    for item in order["items"]:
        product = get_product(item["product_id"])

        update_product_stock(
            item["product_id"],
            product["quantity"] + item["quantity"],
        )

    orders_collection.update_one(
        {"_id": ObjectId(order_id)},
        {"$set": {"status": "cancelled"}},
    )

    return {
        "message": "Order cancelled successfully",
        "order_id": order_id,
        "status": "cancelled",
    }

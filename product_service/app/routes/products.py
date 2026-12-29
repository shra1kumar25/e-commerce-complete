"""API routes for product CRUD and stock management operations."""

from bson import ObjectId
from fastapi import APIRouter, HTTPException
from pymongo.errors import PyMongoError

from app.database import products_collection
from app.exceptions import ProductDatabaseError
from app.schemas import ProductCreate, ProductUpdate, StockUpdate

router = APIRouter(prefix="/products", tags=["Products"])


def serialize_product(product):
    """Convert MongoDB ObjectId into a JSON-compatible product ID."""
    product["id"] = str(product.pop("_id"))
    return product


@router.post("/")
def create_product(product: ProductCreate):
    """Create a new product in the database."""
    try:
        product_data = product.model_dump()
        result = products_collection.insert_one(product_data)

        return {
            "message": "Product created successfully",
            "product_id": str(result.inserted_id),
        }

    except PyMongoError as exc:
        raise ProductDatabaseError("Failed to create product") from exc


@router.get("/")
def get_products():
    """Retrieve all products from the database."""
    try:
        products = list(products_collection.find())
        return [serialize_product(p) for p in products]

    except PyMongoError as exc:
        raise ProductDatabaseError("Failed to retrieve products") from exc


@router.get("/{product_id}")
def get_product(product_id: str):
    """Retrieve a product using its MongoDB ID."""
    if not ObjectId.is_valid(product_id):
        raise HTTPException(status_code=400, detail="Invalid product ID")

    try:
        product = products_collection.find_one({"_id": ObjectId(product_id)})

        if not product:
            raise HTTPException(status_code=404, detail="Product not found")

        return serialize_product(product)

    except PyMongoError as exc:
        raise ProductDatabaseError("Failed to retrieve product") from exc


@router.put("/{product_id}")
def update_product(product_id: str, product: ProductUpdate):
    """Update the details of an existing product."""
    if not ObjectId.is_valid(product_id):
        raise HTTPException(status_code=400, detail="Invalid product ID")

    update_data = product.model_dump(exclude_unset=True)

    if not update_data:
        raise HTTPException(status_code=400, detail="No update data provided")

    try:
        result = products_collection.update_one(
            {"_id": ObjectId(product_id)},
            {"$set": update_data},
        )

        if result.matched_count == 0:
            raise HTTPException(status_code=404, detail="Product not found")

        return {"message": "Product updated successfully"}

    except PyMongoError as exc:
        raise ProductDatabaseError("Failed to update product") from exc


@router.delete("/{product_id}")
def delete_product(product_id: str):
    """Delete an existing product from the database."""
    if not ObjectId.is_valid(product_id):
        raise HTTPException(status_code=400, detail="Invalid product ID")

    try:
        result = products_collection.delete_one({"_id": ObjectId(product_id)})

        if result.deleted_count == 0:
            raise HTTPException(status_code=404, detail="Product not found")

        return {"message": "Product deleted successfully"}

    except PyMongoError as exc:
        raise ProductDatabaseError("Failed to delete product") from exc


@router.patch("/{product_id}/stock")
def update_stock(product_id: str, stock: StockUpdate):
    """Update the stock quantity of an existing product."""
    if not ObjectId.is_valid(product_id):
        raise HTTPException(status_code=400, detail="Invalid product ID")

    try:
        result = products_collection.update_one(
            {"_id": ObjectId(product_id)},
            {"$set": {"quantity": stock.quantity}},
        )

        if result.matched_count == 0:
            raise HTTPException(status_code=404, detail="Product not found")

        return {"message": "Stock updated successfully"}

    except PyMongoError as exc:
        raise ProductDatabaseError("Failed to update stock") from exc

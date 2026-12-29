import sys
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock
from pymongo.errors import PyMongoError

import pytest
from bson import ObjectId
from fastapi.testclient import TestClient

# Make the product service package available to its internal imports.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "product_service"))

from app.main import app
from app.routes import products as product_routes


@pytest.fixture
def api_client(monkeypatch):
    mock_collection = MagicMock()
    monkeypatch.setattr(
        product_routes,
        "products_collection",
        mock_collection,
    )
    return TestClient(app), mock_collection


def test_product_service_health(api_client):
    client, _ = api_client

    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "Running"


def test_create_product(api_client):
    client, collection = api_client
    product_id = ObjectId()
    collection.insert_one.return_value = SimpleNamespace(inserted_id=product_id)

    response = client.post(
        "/products/",
        json={
            "name": "HP Laptop",
            "description": "HP Pavilion",
            "price": 55000,
            "quantity": 10,
            "category": "Electronics",
        },
    )

    assert response.status_code == 200
    assert response.json()["product_id"] == str(product_id)
    collection.insert_one.assert_called_once()


def test_get_all_products(api_client):
    client, collection = api_client
    product_id = ObjectId()
    collection.find.return_value = [
        {
            "_id": product_id,
            "name": "HP Laptop",
            "price": 55000,
            "quantity": 10,
        }
    ]

    response = client.get("/products/")

    assert response.status_code == 200
    assert response.json()[0]["id"] == str(product_id)


def test_get_product_by_id(api_client):
    client, collection = api_client
    product_id = ObjectId()
    collection.find_one.return_value = {
        "_id": product_id,
        "name": "HP Laptop",
        "price": 55000,
        "quantity": 10,
    }

    response = client.get(f"/products/{product_id}")

    assert response.status_code == 200
    assert response.json()["name"] == "HP Laptop"


def test_get_product_with_invalid_id(api_client):
    client, _ = api_client

    response = client.get("/products/invalid-id")

    assert response.status_code == 400
    assert response.json()["detail"] == "Invalid product ID"


def test_get_nonexistent_product(api_client):
    client, collection = api_client
    collection.find_one.return_value = None

    response = client.get(f"/products/{ObjectId()}")

    assert response.status_code == 404
    assert response.json()["detail"] == "Product not found"


def test_update_product(api_client):
    client, collection = api_client
    collection.update_one.return_value = SimpleNamespace(matched_count=1)

    response = client.put(
        f"/products/{ObjectId()}",
        json={"name": "Updated Laptop"},
    )

    assert response.status_code == 200
    assert response.json()["message"] == "Product updated successfully"


def test_delete_product(api_client):
    client, collection = api_client
    collection.delete_one.return_value = SimpleNamespace(deleted_count=1)

    response = client.delete(f"/products/{ObjectId()}")

    assert response.status_code == 200
    assert response.json()["message"] == "Product deleted successfully"


def test_update_stock(api_client):
    client, collection = api_client
    collection.update_one.return_value = SimpleNamespace(matched_count=1)

    response = client.patch(
        f"/products/{ObjectId()}/stock",
        json={"quantity": 20},
    )

    assert response.status_code == 200
    assert response.json()["message"] == "Stock updated successfully"


def test_create_product_database_error(api_client):
    client, collection = api_client

    collection.insert_one.side_effect = PyMongoError("Database connection failed")

    response = client.post(
        "/products/",
        json={
            "name": "HP Laptop",
            "description": "HP Pavilion",
            "price": 55000,
            "quantity": 10,
            "category": "Electronics",
        },
    )

    assert response.status_code == 503
    assert response.json()["error"] == "Database operation failed"

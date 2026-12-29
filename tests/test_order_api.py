import sys
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock
from pymongo.errors import PyMongoError

import pytest
from bson import ObjectId
from fastapi.testclient import TestClient

# Isolate the order service's internal "app" package.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "order_service"))

for module_name in list(sys.modules):
    if module_name == "app" or module_name.startswith("app."):
        del sys.modules[module_name]

from app.main import app
from app.routes import orders as order_routes

# Prevent conflicts with the product service's separate "app" package.
for module_name in list(sys.modules):
    if module_name == "app" or module_name.startswith("app."):
        del sys.modules[module_name]


@pytest.fixture
def api_client(monkeypatch):
    mock_collection = MagicMock()

    monkeypatch.setattr(
        order_routes,
        "orders_collection",
        mock_collection,
    )

    client = TestClient(app)
    return client, mock_collection


def test_order_service_health(api_client):
    client, _ = api_client

    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "Running"


def test_create_order(api_client, monkeypatch):
    client, collection = api_client
    order_id = ObjectId()

    monkeypatch.setattr(
        order_routes,
        "get_product",
        lambda product_id: {
            "name": "HP Laptop",
            "price": 55000,
            "quantity": 10,
        },
    )
    stock_mock = MagicMock()
    monkeypatch.setattr(order_routes, "update_product_stock", stock_mock)

    collection.insert_one.return_value = SimpleNamespace(inserted_id=order_id)

    response = client.post(
        "/orders/",
        json={
            "customer_name": "Rahul Kumar",
            "items": [{"product_id": "123456", "quantity": 2}],
        },
    )

    assert response.status_code == 200
    assert response.json()["order_id"] == str(order_id)
    assert response.json()["total_amount"] == 110000
    assert response.json()["status"] == "placed"
    stock_mock.assert_called_once_with("123456", 8)


def test_create_order_with_insufficient_stock(api_client, monkeypatch):
    client, collection = api_client

    monkeypatch.setattr(
        order_routes,
        "get_product",
        lambda product_id: {
            "name": "HP Laptop",
            "price": 55000,
            "quantity": 1,
        },
    )

    response = client.post(
        "/orders/",
        json={
            "customer_name": "Rahul Kumar",
            "items": [{"product_id": "123456", "quantity": 2}],
        },
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Insufficient stock for HP Laptop"
    collection.insert_one.assert_not_called()


def test_get_all_orders(api_client):
    client, collection = api_client
    order_id = ObjectId()

    collection.find.return_value = [
        {
            "_id": order_id,
            "customer_name": "Rahul Kumar",
            "total_amount": 110000,
            "status": "placed",
        }
    ]

    response = client.get("/orders/")

    assert response.status_code == 200
    assert response.json()[0]["id"] == str(order_id)


def test_get_order_by_id(api_client):
    client, collection = api_client
    order_id = ObjectId()

    collection.find_one.return_value = {
        "_id": order_id,
        "customer_name": "Rahul Kumar",
        "total_amount": 110000,
        "status": "placed",
    }

    response = client.get(f"/orders/{order_id}")

    assert response.status_code == 200
    assert response.json()["customer_name"] == "Rahul Kumar"


def test_get_order_with_invalid_id(api_client):
    client, _ = api_client

    response = client.get("/orders/invalid-id")

    assert response.status_code == 400
    assert response.json()["detail"] == "Invalid order ID"


def test_get_nonexistent_order(api_client):
    client, collection = api_client
    collection.find_one.return_value = None

    response = client.get(f"/orders/{ObjectId()}")

    assert response.status_code == 404
    assert response.json()["detail"] == "Order not found"


def test_cancel_order(api_client, monkeypatch):
    client, collection = api_client
    order_id = ObjectId()

    collection.find_one.return_value = {
        "_id": order_id,
        "status": "placed",
        "items": [{"product_id": "123456", "quantity": 2}],
    }

    monkeypatch.setattr(
        order_routes,
        "get_product",
        lambda product_id: {"quantity": 8},
    )
    stock_mock = MagicMock()
    monkeypatch.setattr(order_routes, "update_product_stock", stock_mock)

    response = client.patch(f"/orders/{order_id}/cancel")

    assert response.status_code == 200
    assert response.json()["status"] == "cancelled"
    stock_mock.assert_called_once_with("123456", 10)
    collection.update_one.assert_called_once()


def test_cancel_already_cancelled_order(api_client):
    client, collection = api_client
    order_id = ObjectId()

    collection.find_one.return_value = {
        "_id": order_id,
        "status": "cancelled",
        "items": [],
    }

    response = client.patch(f"/orders/{order_id}/cancel")

    assert response.status_code == 400
    assert "already cancelled" in response.json()["detail"]


def test_create_order_database_error(api_client, monkeypatch):
    client, collection = api_client

    monkeypatch.setattr(
        order_routes,
        "get_product",
        lambda product_id: {
            "name": "HP Laptop",
            "price": 55000,
            "quantity": 10,
        },
    )

    monkeypatch.setattr(
        order_routes,
        "update_product_stock",
        MagicMock(),
    )

    collection.insert_one.side_effect = PyMongoError("Database connection failed")

    response = client.post(
        "/orders/",
        json={
            "customer_name": "Rahul Kumar",
            "items": [{"product_id": "123456", "quantity": 2}],
        },
    )

    assert response.status_code == 503
    assert response.json()["error"] == "Database operation failed"

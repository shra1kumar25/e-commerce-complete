import pytest
from pydantic import ValidationError

from product_service.app.schemas import ProductCreate
from order_service.app.schemas import OrderItem, OrderCreate


def test_valid_product():
    product = ProductCreate(
        name="HP Laptop",
        description="HP Pavilion",
        price=55000,
        quantity=10,
        category="Electronics"
    )
    assert product.quantity == 10


def test_invalid_product_price():
    with pytest.raises(ValidationError):
        ProductCreate(
            name="HP Laptop",
            description="HP Pavilion",
            price=-100,
            quantity=10,
            category="Electronics"
        )


def test_valid_order_item():
    item = OrderItem(
        product_id="123456",
        quantity=2
    )
    assert item.quantity == 2


def test_invalid_order_quantity():
    with pytest.raises(ValidationError):
        OrderItem(
            product_id="123456",
            quantity=0
        )


def test_valid_order():
    order = OrderCreate(
        customer_name="Rahul Kumar",
        items=[
            OrderItem(product_id="123456", quantity=2)
        ]
    )
    assert order.customer_name == "Rahul Kumar"
    assert len(order.items) == 1

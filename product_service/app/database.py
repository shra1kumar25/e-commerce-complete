"""Database connection and collection setup for the product service."""

import os

from pymongo import MongoClient

MONGO_URL = os.getenv(
    "MONGO_URL",
    "mongodb://localhost:27017",
)

client: MongoClient = MongoClient(MONGO_URL)

db = client["ecommerce_products"]

products_collection = db["products"]

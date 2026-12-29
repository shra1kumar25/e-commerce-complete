"""Custom exceptions for the product service."""


class ProductDatabaseError(Exception):
    """Raised when a product database operation fails."""


class ProductNotFoundError(Exception):
    """Raised when a requested product does not exist."""

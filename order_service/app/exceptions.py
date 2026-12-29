"""Custom exceptions for the order service."""


class OrderDatabaseError(Exception):
    """Raised when an order database operation fails."""


class OrderProcessingError(Exception):
    """Raised when order processing fails."""

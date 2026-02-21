"""
Async Binance Futures Trading Bot Package

This package provides:
- Async REST client for Binance Futures Testnet
- Order execution service
- Input validation utilities
- Custom exception hierarchy
- Logging configuration

Designed for extensibility and production readiness.
"""

from .client import BinanceFuturesAsyncClient
from .orders import OrderService
from .validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
)
from .exceptions import (
    TradingBotError,
    ValidationError,
    APIRequestError,
)

__all__ = [
    "BinanceFuturesAsyncClient",
    "OrderService",
    "validate_symbol",
    "validate_side",
    "validate_order_type",
    "validate_quantity",
    "validate_price",
    "TradingBotError",
    "ValidationError",
    "APIRequestError",
]
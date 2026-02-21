from .exceptions import ValidationError

def validate_symbol(symbol: str):
    if not symbol or not symbol.endswith("USDT"):
        raise ValidationError("Symbol must end with USDT")
    return symbol.upper()

def validate_side(side: str):
    if side.upper() not in ["BUY", "SELL"]:
        raise ValidationError("Side must be BUY or SELL")
    return side.upper()

def validate_order_type(order_type: str):
    allowed = ["MARKET", "LIMIT", "STOP_MARKET"]
    if order_type.upper() not in allowed:
        raise ValidationError(f"Order type must be one of {allowed}")
    return order_type.upper()

def validate_quantity(quantity: float):
    if quantity <= 0:
        raise ValidationError("Quantity must be positive")
    return quantity

def validate_price(price: float, order_type: str):
    if order_type == "LIMIT" and (price is None or price <= 0):
        raise ValidationError("Price required for LIMIT order")
    return price
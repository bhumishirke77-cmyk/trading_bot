"""
Input validation for CLI-supplied order parameters.

Keeping validation separate from the CLI and API layers makes it easy to
unit test and reuse (e.g. if a future UI is added on top of the same bot).
"""

VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT"}


class ValidationError(Exception):
    """Raised when user-supplied order parameters fail validation."""


def validate_symbol(symbol: str) -> str:
    if not symbol or not symbol.isalnum():
        raise ValidationError(f"Invalid symbol '{symbol}'. Expected format like 'BTCUSDT'.")
    return symbol.upper()


def validate_side(side: str) -> str:
    side = side.upper()
    if side not in VALID_SIDES:
        raise ValidationError(f"Invalid side '{side}'. Must be one of {sorted(VALID_SIDES)}.")
    return side


def validate_order_type(order_type: str) -> str:
    order_type = order_type.upper()
    if order_type not in VALID_ORDER_TYPES:
        raise ValidationError(
            f"Invalid order type '{order_type}'. Must be one of {sorted(VALID_ORDER_TYPES)}."
        )
    return order_type


def validate_quantity(quantity: float) -> float:
    try:
        quantity = float(quantity)
    except (TypeError, ValueError):
        raise ValidationError(f"Quantity must be numeric, got '{quantity}'.")
    if quantity <= 0:
        raise ValidationError("Quantity must be greater than zero.")
    return quantity


def validate_price(price, order_type: str):
    """Price is required for LIMIT orders and must be a positive number."""
    if order_type == "LIMIT":
        if price is None:
            raise ValidationError("Price is required for LIMIT orders.")
        try:
            price = float(price)
        except (TypeError, ValueError):
            raise ValidationError(f"Price must be numeric, got '{price}'.")
        if price <= 0:
            raise ValidationError("Price must be greater than zero.")
        return price
    # MARKET orders ignore price
    return None


def validate_order_params(symbol: str, side: str, order_type: str, quantity, price=None):
    """Run all validations and return a clean, normalized dict of params."""
    clean_symbol = validate_symbol(symbol)
    clean_side = validate_side(side)
    clean_type = validate_order_type(order_type)
    clean_qty = validate_quantity(quantity)
    clean_price = validate_price(price, clean_type)

    return {
        "symbol": clean_symbol,
        "side": clean_side,
        "order_type": clean_type,
        "quantity": clean_qty,
        "price": clean_price,
    }

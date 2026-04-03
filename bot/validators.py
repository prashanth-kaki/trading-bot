def validate_symbol(symbol: str) -> str:
    """Ensure the symbol is uppercase and looks valid."""
    symbol = symbol.strip().upper()
    if not symbol.isalnum() or len(symbol) < 4:
        raise ValueError("Invalid symbol. Must be alphanumeric and at least 4 characters (e.g. BTCUSDT).")
    return symbol

def validate_side(side: str) -> str:
    side = side.strip().upper()
    if side not in ["BUY", "SELL"]:
        raise ValueError("Invalid side. Must be 'BUY' or 'SELL'.")
    return side

def validate_order_type(order_type: str) -> str:
    order_type = order_type.strip().upper()
    if order_type not in ["MARKET", "LIMIT", "STOP_MARKET"]:
        raise ValueError("Invalid order type. Must be 'MARKET', 'LIMIT', or 'STOP_MARKET'.")
    return order_type

def validate_quantity(quantity: float) -> float:
    try:
        qty = float(quantity)
        if qty <= 0:
            raise ValueError("Quantity must be greater than 0.")
        return qty
    except ValueError:
        raise ValueError("Quantity must be a valid number greater than 0.")

def validate_price(price, order_type: str):
    if order_type in ["LIMIT", "STOP_MARKET"]:
        if price is None:
            raise ValueError(f"Price is required for {order_type} orders.")
        try:
            p = float(price)
            if p <= 0:
                raise ValueError("Price must be greater than 0.")
            return p
        except ValueError:
            raise ValueError("Price must be a valid number greater than 0.")
    return None

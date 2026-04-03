from binance.exceptions import BinanceAPIException, BinanceRequestException
from .client import get_binance_client
from .logging_config import get_logger

logger = get_logger(__name__)

def place_order(symbol: str, side: str, order_type: str, quantity: float, price: float = None) -> dict:
    """
    Places an order on Binance Futures Testnet.
    
    Returns the mapped response on success.
    Raises exceptions on failure to be handled by the CLI.
    """
    try:
        client = get_binance_client()
        
        order_params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity
        }

        if order_type == "LIMIT":
            order_params["price"] = price
            order_params["timeInForce"] = "GTC"
        elif order_type == "STOP_MARKET":
            order_params["stopPrice"] = price

        logger.info(f"Attempting to place {side} {order_type} order for {quantity} {symbol}.")
        logger.debug(f"Order params: {order_params}")

        response = client.futures_create_order(**order_params)
        
        logger.info(f"Order placed successfully. Order ID: {response.get('orderId')}")
        logger.debug(f"Order response: {response}")
        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API Exception: {e.status_code} - {e.message}")
        raise
    except BinanceRequestException as e:
        logger.error(f"Binance Request Exception: {str(e)}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error when placing order: {str(e)}")
        raise

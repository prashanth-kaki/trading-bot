import os
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from dotenv import load_dotenv

from .logging_config import get_logger

logger = get_logger(__name__)

def get_binance_client() -> Client:
    """
    Initializes and returns the Binance Client pointed to the Futures Testnet.
    """
    load_dotenv()
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        logger.error("API keys missing from .env file.")
        raise ValueError("BINANCE_API_KEY and BINANCE_API_SECRET must be set in the .env file.")

    logger.info("Initializing Binance Futures Testnet client.")
    client = Client(api_key, api_secret, testnet=True)
    return client

import os
import logging
from binance.client import Client
from dotenv import load_dotenv

# Set up logging configuration to save logs to a file in the root directory
logging.basicConfig(
    filename='trading_bot.log',
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

# Load environment variables from the .env file
load_dotenv()

API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_API_SECRET")

def get_binance_client() -> Client:
    """
    Initializes and returns a Binance Client configured for the Testnet.
    Raises ValueError if API keys are not found in the environment.
    """
    if not API_KEY or not API_SECRET:
        logging.error("API keys missing from .env file.")
        raise ValueError("BINANCE_API_KEY and BINANCE_API_SECRET must be set in .env")
    
    logging.info("Initializing Binance Testnet Client.")
    # Initialize Binance client with testnet=True for Futures
    client = Client(API_KEY, API_SECRET, testnet=True)
    return client

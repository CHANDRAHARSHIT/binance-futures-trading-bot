import logging
from bot.client import get_binance_client
from binance.exceptions import BinanceAPIException, BinanceRequestException

def _print_order_success(order: dict):
    """Parses and prints the required order fields upon success."""
    print("\n--- Order Successfully Placed ---")
    print(f"Order ID: {order.get('orderId')}")
    print(f"Status: {order.get('status')}")
    print(f"Executed Qty: {order.get('executedQty')}")
    print(f"Average Price: {order.get('avgPrice', 'N/A')}\n")

def place_market_order(symbol: str, side: str, quantity: float):
    """
    Places a MARKET order on Binance Futures.
    """
    client = get_binance_client()
    logging.info(f"Attempting to place MARKET {side} order for {quantity} {symbol}")
    
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side.upper(),
            type='MARKET',
            quantity=quantity
        )
        logging.info(f"MARKET order successful: {order}")
        _print_order_success(order)
        return order
        
    except BinanceAPIException as e:
        logging.error(f"Binance API Exception in MARKET order: {e.status_code} - {e.message}")
        print(f"Error: {e.message}")
        return None
    except BinanceRequestException as e:
        logging.error(f"Binance Request Exception in MARKET order: {e}")
        print(f"Request Error: {e}")
        return None
    except Exception as e:
        logging.error(f"Unexpected error in MARKET order: {e}")
        print(f"Unexpected Error: {e}")
        return None

def place_limit_order(symbol: str, side: str, quantity: float, price: float):
    """
    Places a LIMIT order on Binance Futures.
    """
    client = get_binance_client()
    logging.info(f"Attempting to place LIMIT {side} order for {quantity} {symbol} at {price}")
    
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side.upper(),
            type='LIMIT',
            quantity=quantity,
            price=price,
            timeInForce='GTC'
        )
        logging.info(f"LIMIT order successful: {order}")
        _print_order_success(order)
        return order
        
    except BinanceAPIException as e:
        logging.error(f"Binance API Exception in LIMIT order: {e.status_code} - {e.message}")
        print(f"Error: {e.message}")
        return None
    except BinanceRequestException as e:
        logging.error(f"Binance Request Exception in LIMIT order: {e}")
        print(f"Request Error: {e}")
        return None
    except Exception as e:
        logging.error(f"Unexpected error in LIMIT order: {e}")
        print(f"Unexpected Error: {e}")
        return None

def place_stop_order(symbol: str, side: str, stop_price: float, quantity: float):
    """
    Places a STOP_MARKET order on Binance Futures.
    """
    client = get_binance_client()
    logging.info(f"Attempting to place STOP_MARKET {side} order for {quantity} {symbol} at stop price {stop_price}")
    
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side.upper(),
            type='STOP_MARKET',
            quantity=quantity,
            stopPrice=stop_price,
            workingType='CONTRACT_PRICE'
        )
        logging.info(f"STOP_MARKET order successful: {order}")
        _print_order_success(order)
        return order
        
    except BinanceAPIException as e:
        logging.error(f"Binance API Exception in STOP_MARKET order: {e.status_code} - {e.message}")
        print(f"Error: {e.message}")
        return None
    except BinanceRequestException as e:
        logging.error(f"Binance Request Exception in STOP_MARKET order: {e}")
        print(f"Request Error: {e}")
        return None
    except Exception as e:
        logging.error(f"Order Failed: {e}")
        print(f"Unexpected Error: {e}")
        return None

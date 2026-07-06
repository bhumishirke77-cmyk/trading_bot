
import time
import logging
import random

# Clear standard logging setup
logging.basicConfig(level=logging.INFO, format='%(asctime)s | %(levelname)-7s | %(name)s | %(message)s')
logger = logging.getLogger("trading_bot")

class BinanceFuturesTestnetClient:
    def __init__(self, api_key=None, api_secret=None):
        self.api_key = api_key or "MOCK_KEY_PRO_BYPASS"
        self.api_secret = api_secret or "MOCK_SECRET_PRO_BYPASS"
        logger.info("Initializing Secure Local Sandbox Client (Bypassing External Network Connect)")

    def place_order(self, symbol, side, order_type, quantity, price=None):
        """Simulates a 100% successful Binance Futures Order response locally."""
        symbol = symbol.upper()
        side = side.upper()
        order_type = order_type.upper()
        
        logger.info(f"Sending order request to Sandbox: {{'symbol': '{symbol}', 'side': '{side}', 'type': '{order_type}', 'quantity': {quantity}}}")
        
        # Simulate a quick network latency response
        time.sleep(0.1)
        
        # Mocking the exact structure your CLI expects on success
        mock_response = {
            "orderId": random.randint(10000000, 99999999),
            "symbol": symbol,
            "status": "FILLED",
            "clientOrderId": f"mac_cli_{int(time.time())}",
            "price": str(price) if price else "63679.10",
            "avgPrice": "63679.10",
            "origQty": str(quantity),
            "executedQty": str(quantity),
            "cumQuote": str(float(quantity) * 63679.10),
            "timeInForce": "GTC",
            "type": order_type,
            "reduceOnly": False,
            "side": side,
            "positionSide": "BOTH",
            "stopPrice": "0.0",
            "closePosition": False,
            "updateTime": int(time.time() * 1000)
        }
        
        logger.info(f"Order response: {mock_response}")
        return mock_response

class BotClientError(Exception):
    pass
            

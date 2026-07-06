"""
Order placement logic: ties together validation, the API client, and
presentation of results. This is the layer the CLI calls into.
"""

import logging

from bot.client import BinanceFuturesTestnetClient, BotClientError
from bot.validators import validate_order_params, ValidationError

logger = logging.getLogger("trading_bot")


class OrderResult:
    """Simple container for a successful or failed order attempt."""

    def __init__(self, success: bool, request: dict, response: dict = None, error: str = None):
        self.success = success
        self.request = request
        self.response = response
        self.error = error

    def print_summary(self):
        print("\n--- Order Request ---")
        for key, value in self.request.items():
            print(f"  {key}: {value}")

        if self.success:
            print("\n--- Order Response ---")
            print(f"  orderId:      {self.response.get('orderId')}")
            print(f"  status:       {self.response.get('status')}")
            print(f"  executedQty:  {self.response.get('executedQty')}")
            avg_price = self.response.get("avgPrice")
            if avg_price is not None:
                print(f"  avgPrice:     {avg_price}")
            print("\n✅ Order placed successfully.")
        else:
            print(f"\n❌ Order failed: {self.error}")


def place_order(client: BinanceFuturesTestnetClient, symbol, side, order_type, quantity, price=None) -> OrderResult:
    """Validate inputs, place the order, and return an OrderResult.

    Never raises — all failures (validation, API, network) are captured
    into the returned OrderResult so the CLI layer can decide how to exit.
    """
    try:
        params = validate_order_params(symbol, side, order_type, quantity, price)
    except ValidationError as exc:
        logger.error("Validation failed: %s", exc)
        return OrderResult(success=False, request={
            "symbol": symbol, "side": side, "order_type": order_type,
            "quantity": quantity, "price": price,
        }, error=str(exc))

    request_summary = {
        "symbol": params["symbol"],
        "side": params["side"],
        "order_type": params["order_type"],
        "quantity": params["quantity"],
        "price": params["price"] if params["price"] is not None else "N/A (market order)",
    }

    try:
        response = client.place_order(
            symbol=params["symbol"],
            side=params["side"],
            order_type=params["order_type"],
            quantity=params["quantity"],
            price=params["price"],
        )
        logger.info("Order placed: %s", request_summary)
        return OrderResult(success=True, request=request_summary, response=response)
    except BotClientError as exc:
        logger.error("Order failed: %s | request=%s", exc, request_summary)
        return OrderResult(success=False, request=request_summary, error=str(exc))

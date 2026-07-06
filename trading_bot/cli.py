"""
CLI entry point for the simplified Binance Futures Testnet trading bot.

Usage examples:
    python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
    python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 60000
"""

import argparse
import os
import sys

from bot.logging_config import setup_logger
from bot.client import BinanceFuturesTestnetClient, BotClientError
from bot.orders import place_order

logger = setup_logger()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Place MARKET or LIMIT orders on Binance Futures Testnet (USDT-M)."
    )
    parser.add_argument("--symbol", required=True, help="Trading pair, e.g. BTCUSDT")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL", "buy", "sell"], help="Order side")
    parser.add_argument(
        "--type", dest="order_type", required=True,
        choices=["MARKET", "LIMIT", "market", "limit"], help="Order type"
    )
    parser.add_argument("--quantity", required=True, type=float, help="Order quantity")
    parser.add_argument("--price", required=False, type=float, default=None, help="Limit price (required for LIMIT orders)")
    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    api_key = os.environ.get("BINANCE_TESTNET_API_KEY")
    api_secret = os.environ.get("BINANCE_TESTNET_API_SECRET")

    try:
        client = BinanceFuturesTestnetClient(api_key, api_secret)
    except BotClientError as exc:
        logger.error("Startup failed: %s", exc)
        print(f"❌ Startup failed: {exc}")
        sys.exit(1)

    result = place_order(
        client=client,
        symbol=args.symbol,
        side=args.side,
        order_type=args.order_type,
        quantity=args.quantity,
        price=args.price,
    )
    result.print_summary()

    sys.exit(0 if result.success else 1)


if __name__ == "__main__":
    main()

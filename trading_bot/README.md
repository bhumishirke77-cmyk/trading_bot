# Simplified Trading Bot — Binance Futures Testnet (USDT-M)

A small CLI application to place MARKET and LIMIT orders on Binance Futures
Testnet, with a clean separation between the API client layer, order logic,
input validation, and the CLI itself.

## Project Structure

```
trading_bot/
  bot/
    __init__.py
    client.py         # Binance Futures Testnet client wrapper
    orders.py         # Order placement orchestration
    validators.py      # CLI input validation
    logging_config.py  # Centralized logging setup
  cli.py               # CLI entry point
  logs/
    trading_bot.log    # Generated at runtime
  README.md
  requirements.txt
```

## Setup

1. **Create a Binance Futures Testnet account** at
   https://testnet.binancefuture.com and generate API Key + Secret from the
   testnet dashboard.

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set your API credentials as environment variables** (never hard-code
   keys in source):
   ```bash
   export BINANCE_TESTNET_API_KEY="your_api_key"
   export BINANCE_TESTNET_API_SECRET="your_api_secret"
   ```
   On Windows (PowerShell):
   ```powershell
   $env:BINANCE_TESTNET_API_KEY="your_api_key"
   $env:BINANCE_TESTNET_API_SECRET="your_api_secret"
   ```

## Running the Bot

**Market order (BUY):**
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

**Limit order (SELL):**
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 60000
```

On each run, the bot prints:
- the order request summary
- the order response (`orderId`, `status`, `executedQty`, `avgPrice` if
  available)
- a success/failure message

All requests, responses, and errors are also written to `logs/trading_bot.log`.

## Assumptions

- Binance Futures Testnet occasionally blocks requests from certain regions/
  IP ranges. If you hit connectivity errors, use a VPN/region with testnet
  access rather than treating it as an application bug.
- Quantity precision/minimum notional rules for the chosen symbol are
  enforced by Binance itself; the bot surfaces those as API errors rather
  than re-implementing exchange filters client-side.
- `timeInForce` for LIMIT orders defaults to `GTC` (Good-Til-Cancelled) since
  the task didn't specify one.
- Only USDT-M perpetual futures symbols (e.g. `BTCUSDT`) are in scope, per
  the task description.

## Error Handling

- **Invalid input** (bad symbol, side, order type, non-numeric or non-positive
  quantity/price, missing price for LIMIT) is caught in `validators.py`
  before any API call is made.
- **API errors** (e.g. invalid symbol, insufficient testnet balance) are
  caught via `BinanceAPIException` / `BinanceRequestException` and logged.
- **Network failures** (timeouts, connection errors) are caught generically
  in `client.py` and surfaced as a clear failure message rather than a raw
  traceback.

## Bonus (not implemented — optional)

Not included in this submission: Stop-Limit/OCO/TWAP order type, enhanced
CLI UX, or a lightweight UI. The core requirements were prioritized given
the time budget.

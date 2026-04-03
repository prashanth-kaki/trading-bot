# Binance Futures Testnet Trading Bot

This is a simplified Python trading bot designed to interact with the Binance Futures Testnet (USDT-M). It allows you to place `MARKET`, `LIMIT`, and `STOP_MARKET` orders cleanly via an interactive and user-friendly CLI.

## Core Features
*   **Binance Futures (Testnet) Integration**: Uses `python-binance` to interact securely with the testnet.
*   **Beautiful CLI UI**: Built with `click`, `rich`, and `questionary` for validation, prompts, and formatted tables.
*   **Supported Orders**: `MARKET`, `LIMIT`, and `STOP_MARKET` (`BUY`/`SELL`).
*   **Validation**: Robust input validation before any network request is made.
*   **Structured Logging**: Clean terminal output plus background file logging (`logs/trading.log`) containing debugging information and raw payloads.

## Setup Instructions

1. **Prerequisites**: Python 3.8+
2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Configure API Keys**:
   - Create a Binance Futures Testnet account at [https://testnet.binancefuture.com](https://testnet.binancefuture.com)
   - Generate your API Key and Secret.
   - Rename `.env.example` to `.env` (or use the one provided) and add your keys:
   ```env
   BINANCE_API_KEY=your_testnet_api_key_here
   BINANCE_API_SECRET=your_testnet_secret_key_here
   ```

## How to Run

You can run the bot in fully interactive mode, or by passing arguments directly.

**Interactive Mode:**
```bash
python trading_bot/cli.py
```
*The CLI will gracefully prompt you for symbol, side, order type, and amounts.*

**Automated / Argument Mode:**
```bash
# Place a 0.01 BTCUSDT Market BUY order
python trading_bot/cli.py --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.01

# Place a 0.05 ETHUSDT Limit SELL order at $4000
python trading_bot/cli.py --symbol ETHUSDT --side SELL --order-type LIMIT --quantity 0.05 --price 4000.0
```

## Logs
All API requests, errors, and details are logged in background to `logs/trading.log`. You can include this file in your submission.

## Assumptions
*   The application assumes USDT-margined contracts (as specified).
*   Keys provided must be valid **Testnet** keys. Production keys will throw an error.
*   Stop-Market is implemented as the bonus third order type since it requires slightly different payload configurations (`stopPrice` vs `price`).
*   **Minimum Notional Requirement**: Binance Futures requires orders to have a minimum notional value (Quantity × Price) of at least **100 USDT**. Orders smaller than this (e.g., 0.001 BTC at $40,000 = $40) will be automatically rejected by the API.

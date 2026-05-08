# Binance Futures Testnet Trading Bot

A Python-based trading bot for Binance USDT-M Futures Testnet.

Supports:

- MARKET orders
- LIMIT orders
- STOP-LIMIT orders
- BUY and SELL operations
- CLI-based order placement
- Logging and error handling
- Input validation

---

# Features

## Supported Order Types

| Order Type | Supported |
|------------|------------|
| MARKET     | Yes |
| LIMIT      | Yes |
| STOP_LIMIT | Yes |

---

# Project Structure

```bash
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│   └── exceptions.py
│
├── logs/
│   └── trading_bot.log
│
├── cli.py
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

---

# Setup Instructions

## 1. Clone Repository

```bash
git clone <your_repo_url>
cd binance-futures-testnet-trading-bot
```

---

## 2. Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure Environment Variables

Create `.env` file in root directory.

Example:

```env
BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_api_secret
```

---

# Binance Futures Testnet

Register and generate API keys here:

https://testnet.binancefuture.com

---

# Run Examples

## MARKET BUY Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

---

## MARKET SELL Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type MARKET --quantity 0.001
```

---

## LIMIT BUY Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 60000
```

---

## LIMIT SELL Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 70000
```

---

## STOP-LIMIT BUY Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type STOP_LIMIT --quantity 0.001 --price 65000 --stop-price 64000
```

---

# Example Output

```bash
========== ORDER REQUEST ==========
Symbol       : BTCUSDT
Side         : BUY
Order Type   : MARKET
Quantity     : 0.001

========== ORDER RESPONSE ==========
Order ID      : 123456789
Status        : FILLED
Executed Qty  : 0.001
Average Price : 64000.00

Order placed successfully.
```

---

# Logging

Logs are stored in:

```bash
logs/trading_bot.log
```

Logs include:

- API requests
- API responses
- Validation errors
- Network/API exceptions

---

# Validation

The bot validates:

- Symbol format
- Order side
- Order type
- Quantity
- Price
- Stop price

---

# Assumptions

- User already has Binance Futures Testnet account
- API credentials are valid
- Only USDT-M Futures supported
- LIMIT and STOP_LIMIT use GTC timeInForce

---

# Technologies Used

- Python 3.x
- python-binance
- argparse
- logging
- python-dotenv

---

# Future Improvements

- OCO orders
- Grid trading
- TWAP strategy
- Web dashboard
- Database storage
- Docker support

---

# Author

Soumay Verma
import os

from binance.client import Client
from dotenv import load_dotenv

load_dotenv()

BASE_URL = "https://testnet.binancefuture.com"


class BinanceFuturesClient:

    def __init__(self):

        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")

        self.client = Client(api_key, api_secret)

        # Binance Futures Testnet URL
        self.client.FUTURES_URL = BASE_URL

    # =========================
    # MARKET ORDER
    # =========================

    def place_market_order(
        self,
        symbol,
        side,
        quantity
    ):

        return self.client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

    # =========================
    # LIMIT ORDER
    # =========================

    def place_limit_order(
        self,
        symbol,
        side,
        quantity,
        price
    ):

        return self.client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )

    # =========================
    # STOP LIMIT ORDER
    # =========================

    def place_stop_limit_order(
        self,
        symbol,
        side,
        quantity,
        price,
        stop_price
    ):

        return self.client.futures_create_order(
            symbol=symbol,
            side=side,
            type="STOP",
            quantity=quantity,
            price=price,
            stopPrice=stop_price,
            timeInForce="GTC"
        )
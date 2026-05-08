from bot.client import BinanceFuturesClient
from bot.logging_config import setup_logger

logger = setup_logger()

class OrderManager:
    def __init__(self):
        self.client = BinanceFuturesClient()

    def place_order(
    self,
    symbol,
    side,
    order_type,
    quantity,
    price=None,
    stop_price=None
):

        logger.info(
            f"Order Request | Symbol={symbol} | Side={side} "
            f"| Type={order_type} | Quantity={quantity} | Price={price} | StopPrice={stop_price}"
        )

        try:
            if order_type == "MARKET":
                response = self.client.place_market_order(
                    symbol, side, quantity
                )

            elif order_type == "LIMIT":
                response = self.client.place_limit_order(
                    symbol, side, quantity, price
                )
            elif order_type == "STOP_LIMIT":
                response = self.client.place_stop_limit_order(
                symbol,
                side,
                quantity,
                price,
                stop_price
    )

            logger.info(f"API Response | {response}")

            return response

        except Exception as e:
            logger.error(f"Order Failed | {str(e)}")
            raise
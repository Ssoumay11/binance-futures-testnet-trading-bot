import argparse

from bot.orders import OrderManager
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
    validate_stop_price
)
from bot.exceptions import ValidationError


def main():

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument(
        "--symbol",
        required=True,
        help="Trading pair symbol (e.g. BTCUSDT)"
    )

    parser.add_argument(
        "--side",
        required=True,
        help="BUY or SELL"
    )

    parser.add_argument(
        "--type",
        required=True,
        help="MARKET / LIMIT / STOP_LIMIT"
    )

    parser.add_argument(
        "--quantity",
        required=True,
        type=float,
        help="Order quantity"
    )

    parser.add_argument(
        "--price",
        type=float,
        help="Price for LIMIT or STOP_LIMIT orders"
    )

    parser.add_argument(
        "--stop-price",
        type=float,
        help="Stop trigger price for STOP_LIMIT orders"
    )

    args = parser.parse_args()

    try:

        symbol = args.symbol.upper()
        side = args.side.upper()
        order_type = args.type.upper()

        # =========================
        # VALIDATIONS
        # =========================

        validate_symbol(symbol)
        validate_side(side)
        validate_order_type(order_type)
        validate_quantity(args.quantity)
        validate_price(args.price, order_type)
        validate_stop_price(args.stop_price, order_type)

        # =========================
        # PRINT ORDER REQUEST
        # =========================

        print("\n========== ORDER REQUEST ==========")

        print(f"Symbol       : {symbol}")
        print(f"Side         : {side}")
        print(f"Order Type   : {order_type}")
        print(f"Quantity     : {args.quantity}")

        if args.price:
            print(f"Price        : {args.price}")

        if args.stop_price:
            print(f"Stop Price   : {args.stop_price}")

        # =========================
        # PLACE ORDER
        # =========================

        manager = OrderManager()

        response = manager.place_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=args.quantity,
            price=args.price,
            stop_price=args.stop_price
        )

        # =========================
        # PRINT RESPONSE
        # =========================

        print("\n========== ORDER RESPONSE ==========")

        print(f"Order ID      : {response.get('orderId')}")
        print(f"Status        : {response.get('status')}")
        print(f"Executed Qty  : {response.get('executedQty')}")
        print(f"Average Price : {response.get('avgPrice')}")

        print("\nOrder placed successfully.")

    except ValidationError as ve:

        print("\nValidation Error:")
        print(str(ve))

    except Exception as e:

        print("\nAPI Error:")
        print(str(e))


if __name__ == "__main__":
    main()
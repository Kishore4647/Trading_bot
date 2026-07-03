import argparse

from bot.orders import OrderService
from bot.validators import (
    validate_order_type,
    validate_price,
    validate_quantity,
    validate_side,
)


def main():

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument(
        "--symbol",
        required=True,
    )

    parser.add_argument(
        "--side",
        required=True,
    )

    parser.add_argument(
        "--type",
        required=True,
    )

    parser.add_argument(
        "--quantity",
        required=True,
    )

    parser.add_argument(
        "--price",
    )

    args = parser.parse_args()

    try:

        side = validate_side(args.side)

        order_type = validate_order_type(
            args.type
        )

        quantity = validate_quantity(
            args.quantity
        )

        price = validate_price(
            args.price,
            order_type,
        )

        print("\n========== ORDER SUMMARY ==========")

        print(f"Symbol   : {args.symbol.upper()}")

        print(f"Side     : {side}")

        print(f"Type     : {order_type}")

        print(f"Quantity : {quantity}")

        if price:
            print(f"Price    : {price}")

        print("===================================\n")

        response = OrderService().place_order(
            symbol=args.symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price,
        )

        print("SUCCESS\n")

        print(
            f"Order ID      : {response.get('orderId')}"
        )

        print(
            f"Status        : {response.get('status')}"
        )

        print(
            f"Executed Qty  : {response.get('executedQty')}"
        )

        print(
            f"Average Price : {response.get('avgPrice')}"
        )

    except Exception as e:

        print("\nFAILED")

        print(e)


if __name__ == "__main__":
    main()
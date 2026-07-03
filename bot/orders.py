from bot.client import BinanceClient
from bot.logging_config import logger


class OrderService:

    def __init__(self):
        self.client = BinanceClient()

    def place_order(
        self,
        symbol,
        side,
        order_type,
        quantity,
        price=None,
    ):

        payload = {
            "symbol": symbol.upper(),
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }

        if order_type == "LIMIT":

            payload["price"] = price
            payload["timeInForce"] = "GTC"

        logger.info(f"REQUEST : {payload}")

        try:

            response = self.client.send_signed_request(
                "POST",
                "/fapi/v1/order",
                payload,
            )

            logger.info(f"RESPONSE : {response}")

            return response

        except Exception as e:

            logger.exception(str(e))
            raise
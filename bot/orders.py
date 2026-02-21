from .client import BinanceFuturesAsyncClient


class OrderService:
    def __init__(self):
        self.client = BinanceFuturesAsyncClient()

    async def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: float = None,
        stop_price: float = None,
    ):
        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }

        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        if order_type == "STOP_MARKET":
            params["stopPrice"] = stop_price
            params["closePosition"] = "false"

        return await self.client.post("/fapi/v1/order", params)
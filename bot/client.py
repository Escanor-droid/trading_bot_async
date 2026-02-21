import hmac
import hashlib
import logging
from urllib.parse import urlencode

import httpx

from .config import Config
from .exceptions import APIRequestError

logger = logging.getLogger(__name__)


class BinanceFuturesAsyncClient:
    def __init__(self):
        Config.validate()
        self.base_url = Config.BASE_URL
        self.api_key = Config.API_KEY
        self.api_secret = Config.API_SECRET

        print("Loaded API Key:", repr(self.api_key))
        print("Length:", len(self.api_key))

        self.client = httpx.AsyncClient(
            base_url=self.base_url,
            timeout=10.0,
        )

    async def _get_server_time(self):
        response = await self.client.get("/fapi/v1/time")
        response.raise_for_status()
        return response.json()["serverTime"]

    def _sign(self, params: dict) -> str:
        query_string = urlencode(params, doseq=True)
        return hmac.new(
            self.api_secret.encode(),
            query_string.encode(),
            hashlib.sha256
        ).hexdigest()

    async def post(self, endpoint: str, params: dict):
        try:
            server_time = await self._get_server_time()

            params["timestamp"] = server_time
            params["recvWindow"] = 5000
            params["signature"] = self._sign(params)

            headers = {
                "X-MBX-APIKEY": self.api_key
            }

            response = await self.client.post(
                endpoint,
                headers=headers,
                params=params,
            )

            if response.status_code != 200:
                print("Status:", response.status_code)
                print("Body:", response.text)

            response.raise_for_status()
            return response.json()

        except httpx.HTTPError as e:
            raise APIRequestError(str(e))

    async def close(self):
        await self.client.aclose()
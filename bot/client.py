import hashlib
import hmac
import os
import time

import requests
from dotenv import load_dotenv

load_dotenv()


class BinanceClient:

    def __init__(self):

        self.api_key = os.getenv("API_KEY")
        self.api_secret = os.getenv("API_SECRET")
        self.base_url = os.getenv("BASE_URL")

    def _sign(self, query_string):

        return hmac.new(
            self.api_secret.encode(),
            query_string.encode(),
            hashlib.sha256,
        ).hexdigest()

    def send_signed_request(
        self,
        method,
        endpoint,
        params,
    ):

        params["timestamp"] = int(time.time() * 1000)

        query = "&".join(
            f"{k}={v}" for k, v in params.items()
        )

        signature = self._sign(query)

        params["signature"] = signature

        headers = {
            "X-MBX-APIKEY": self.api_key
        }

        if method == "POST":

            response = requests.post(
                self.base_url + endpoint,
                headers=headers,
                params=params,
                timeout=20,
            )

        else:

            response = requests.get(
                self.base_url + endpoint,
                headers=headers,
                params=params,
                timeout=20,
            )

        response.raise_for_status()

        return response.json()
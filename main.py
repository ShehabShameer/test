"""
Fetch and display the current Bitcoin price in USD from CoinDesk API.
"""

import sys
import os

# Try to import requests; if unavailable, fall back to urllib
try:
    import requests
except ImportError:
    import urllib.request
    import json
    def fetch_bitcoin_price() -> float:
        """Fetch price using urllib fallback (CoinGecko API)."""
        url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"
        try:
            with urllib.request.urlopen(url, timeout=10) as response:
                data = json.load(response)
                return data["bitcoin"]["usd"]
        except Exception as e:
            raise RuntimeError(f"Failed to fetch Bitcoin price: {e}")
else:
    def fetch_bitcoin_price() -> float:
        """Call CoinGecko API using requests and return the USD price as a float."""
        url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()
            return data["bitcoin"]["usd"]
        except (requests.RequestException, KeyError) as e:
            raise RuntimeError(f"Failed to fetch Bitcoin price: {e}")


def main() -> None:
    try:
        price = fetch_bitcoin_price()
        print(f"Current Bitcoin price: ${price:,.2f} USD")
    except RuntimeError as err:
        print(err)


if __name__ == "__main__":
    main()

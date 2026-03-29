# bitstamp_api.py
import requests

# INSERT YOUR API KEYS HERE

API_KEY = "YOUR_API_KEY"
API_SECRET = "YOUR_API_SECRET"

BASE_URL = "https://www.bitstamp.net/api/v2"


# CLIENT


def client():
    print("Bitstamp client initialized")


# BUY BTC


def buy(price):

    print("🟢 BUY ORDER EXECUTED")
    print(f"Current price: {price}")

    # SIMULATION
    # Here would be the real API call
    # endpoint = f"{BASE_URL}/buy/market/btcusd/"
    # requests.post(endpoint, data={})


# SELL BTC


def sell(price):

    print("🔴 SELL ORDER EXECUTED")
    print(f"Current price: {price}")
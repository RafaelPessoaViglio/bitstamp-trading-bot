import websocket
import json
from datetime import datetime

from bitstamp_api import buy, sell, client


# WHEN CONNECTED


def on_open(ws):
    print("✅ Connected to Bitstamp WebSocket")

    client()

    subscribe = {
        "event": "bts:subscribe",
        "data": {
            "channel": "live_trades_btcusd"
        }
    }

    ws.send(json.dumps(subscribe))


# RECEIVE TRADE DATA


def on_message(ws, message):

    data = json.loads(message)

    # Ignore messages that are not trades
    if "data" not in data:
        return

    trade = data["data"]

    if "microtimestamp" not in trade:
        return

    price = float(trade["price_str"])
    amount = float(trade["amount_str"])
    timestamp = trade["microtimestamp"]

    # Convert timestamp
    trade_time = datetime.fromtimestamp(int(timestamp) / 1_000_000)

    print("===================================")
    print("📊 NEW BTC/USD TRADE")
    print(f"Date: {trade_time.date()}")
    print(f"Time: {trade_time.time()}")
    print(f"Price: {price}")
    print(f"Amount: {amount}")
    print("===================================")


    # BOT STRATEGY


    if price > 90000:
        sell(price)

    elif price < 80000:
        buy(price)

    else:
        print("⏳ Waiting for opportunity...")


# ERRORS


def on_error(ws, error):
    print("❌ Error:", error)


def on_close(ws, close_status_code, close_msg):
    print("🔌 Connection closed")


# START BOT


if __name__ == "__main__":

    ws = websocket.WebSocketApp(
        "wss://ws.bitstamp.net",
        on_open=on_open,
        on_message=on_message,
        on_error=on_error,
        on_close=on_close
    )

    ws.run_forever()
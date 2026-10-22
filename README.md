# Bitcoin Trading Bot (Bitstamp WebSocket)

A real-time Bitcoin trading bot built in Python that connects to the Bitstamp WebSocket API to monitor live BTC/USD trades and execute automated trading decisions based on predefined price conditions.

---

## Overview

This project demonstrates:

* Real-time WebSocket communication
* Market data streaming
* Automated trading logic
* API integration structure
* Event-driven architecture

The bot listens to live Bitcoin trades from Bitstamp and applies a simple trading strategy based on price thresholds.

---

## Features

* Live BTC/USD trade monitoring
* WebSocket streaming
* Automatic BUY / SELL simulation
* Timestamp conversion and trade visualization
* Modular API structure
* Easy strategy customization

---

## Project Structure

```
.
├── main.py            # WebSocket client and trading logic
├── bitstamp_api.py    # Trading API abstraction
├── requirements.txt   # Project dependencies
└── README.md
```

---

## How It Works

1. Connects to the Bitstamp WebSocket server.
2. Subscribes to the `live_trades_btcusd` channel.
3. Receives real-time trade data.
4. Parses price and timestamp.
5. Executes trading strategy:

```
Price > 90000 → SELL
Price < 80000 → BUY
Otherwise → Wait
```

---

## Installation

### 1. Clone Repository

```
git clone https://github.com/RafaelPessoaViglio/bitstamp-trading-bot
cd bitstamp-trading-bot
```

### 2. Create Virtual Environment (Recommended)

```
python -m venv venv
```

Windows:

```
venv\Scripts\activate
```

Linux / macOS:

```
source venv/bin/activate
```

### 3. Install Dependencies

```
pip install -r requirements.txt
```

---

## Configuration

Before running the bot, configure your API credentials.

Open:

```
bitstamp_api.py
```

Insert your credentials:

```
API_KEY = "YOUR_API_KEY"
API_SECRET = "YOUR_API_SECRET"
```

⚠️ **Never upload real API keys to GitHub.**

---

## Running the Bot

```
python main.py
```

Expected output:

```
Connected to Bitstamp WebSocket
NEW BTC/USD TRADE
Price: XXXXX
Amount: X.XXXX
```

---

## Trading Strategy

Current strategy is intentionally simple:

* Sell when price is high
* Buy when price is low
* Otherwise wait

This project is designed for learning purposes and can be expanded with:

* Technical indicators
* Risk management
* Position sizing
* Machine learning models
* Real order execution

---

## Security Notice

This repository simulates trading behavior.

The BUY and SELL functions currently do **not** execute real orders.

If you plan to implement real trading:

* Store API keys securely
* Use environment variables
* Enable API permission restrictions
* Test with sandbox accounts first

---

## Technologies Used

* Python 3
* WebSocket Client
* Requests
* Bitstamp WebSocket API

---

## Future Improvements

* Environment variable configuration
* Logging system
* Async architecture
* Strategy plugins
* Docker support
* Backtesting module

---

## Disclaimer

This software is provided for educational purposes only.

The author is not responsible for financial losses resulting from automated trading.

---

## Author

Developed as a learning project focused on:

* Networking
* Automation
* API integration
* Real-time systems
* Algorithmic trading fundamentals

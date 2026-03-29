# bitstamp_api.py

import requests

# =============================
# ⚠️ COLOQUE SUAS CHAVES AQUI
# =============================

API_KEY = "SUA_API_KEY"
API_SECRET = "SEU_API_SECRET"

BASE_URL = "https://www.bitstamp.net/api/v2"


# =============================
# CLIENTE
# =============================

def cliente():
    print("Cliente Bitstamp iniciado")


# =============================
# COMPRAR BTC
# =============================

def comprar(preco):

    print("🟢 ORDEM DE COMPRA EXECUTADA")
    print(f"Preço atual: {preco}")

    # ⚠️ SIMULAÇÃO
    # aqui seria a chamada real da API

    # exemplo REAL seria algo assim:
    #
    # endpoint = f"{BASE_URL}/buy/market/btcusd/"
    # requests.post(endpoint, data={})


# =============================
# VENDER BTC
# =============================

def vender(preco):

    print("🔴 ORDEM DE VENDA EXECUTADA")
    print(f"Preço atual: {preco}")

    # ⚠️ SIMULAÇÃO
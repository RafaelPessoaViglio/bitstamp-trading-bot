import websocket
import json
from datetime import datetime

from bitstamp_api import comprar, vender, cliente


# =============================
# QUANDO CONECTA
# =============================

def ao_abrir(ws):
    print("✅ Conectado ao WebSocket Bitstamp")

    cliente()

    subscribe = {
        "event": "bts:subscribe",
        "data": {
            "channel": "live_trades_btcusd"
        }
    }

    ws.send(json.dumps(subscribe))


# =============================
# RECEBE TRADE
# =============================

def ao_receber(ws, mensagem):

    data = json.loads(mensagem)

    # ignora mensagens que não são trades
    if "data" not in data:
        return

    trade = data["data"]

    if "microtimestamp" not in trade:
        return

    preco = float(trade["price_str"])
    quantidade = float(trade["amount_str"])
    timestamp = trade["microtimestamp"]

    # converter timestamp
    tempo = datetime.fromtimestamp(int(timestamp) / 1_000_000)

    print("===================================")
    print("📊 NOVO TRADE BTC/USD")
    print(f"Data: {tempo.date()}")
    print(f"Hora: {tempo.time()}")
    print(f"Preço: {preco}")
    print(f"Quantidade: {quantidade}")
    print("===================================")

    # =============================
    # ESTRATÉGIA DO BOT
    # =============================

    if preco > 90000:
        vender(preco)

    elif preco < 80000:
        comprar(preco)

    else:
        print("⏳ Aguardando oportunidade...")


# =============================
# ERROS
# =============================

def erro(ws, erro):
    print("❌ Erro:", erro)


def ao_fechar(ws, close_status_code, close_msg):
    print("🔌 Conexão fechada")


# =============================
# INICIAR BOT
# =============================

if __name__ == "__main__":

    ws = websocket.WebSocketApp(
        "wss://ws.bitstamp.net",
        on_open=ao_abrir,
        on_message=ao_receber,
        on_error=erro,
        on_close=ao_fechar
    )

    ws.run_forever()
import websocket
import json
from datetime import datetime

def ao_abrir(ws):
    print("Conectado!")

    json_subscribe = {
        "event": "bts:subscribe",
        "data": {
        "channel": "live_trades_btcusd"
        }
    }

    ws.send(json.dumps(json_subscribe))

def vender():
    pass

def comprar():
    pass


def ao_receber(ws, mensagem):
    data = json.loads(mensagem)

    if "data" in data and "microtimestamp" in data["data"]:
        trade = data["data"]

        preco = trade.get("price_str")
        quantidade = trade.get("amount_str")
        timestamp = trade.get("microtimestamp")

        # converter timestamp → data legível
        tempo = datetime.fromtimestamp(int(timestamp) / 1_000_000)

        print(f"Data: {tempo.date()}")
        print(f"Hora: {tempo.time()}")
        print(f"Preço: {preco}")
        print(f"Quantidade: {quantidade}")
        print("-" * 40)

        if preco > 9000:
            vender()
        elif preco < 8100:
            comprar()
        else:
            print("Aguardar...")


def erro(ws, erro):
    print("Erro:", erro)


def ao_fechar(ws, close_status_code, close_msg):
    print("Fechou conexão")



if __name__ == "__main__":
    ws = websocket.WebSocketApp(
        "wss://ws.bitstamp.net",
        on_open=ao_abrir,
        on_message=ao_receber,
        on_error=erro,
        on_close=ao_fechar
    )

    ws.run_forever()
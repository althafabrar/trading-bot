import requests
import time
from config import WEBHOOK_URL, UPDATE_INTERVAL

def get_btc():

    url = "https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT"
    data = requests.get(url).json()

    return data["price"]


def get_gold():

    url = "https://api.metals.live/v1/spot"
    data = requests.get(url).json()

    return data[0]["gold"]


def send_discord(btc, gold):

    payload = {
        "content": f"""
📊 MARKET UPDATE

₿ BTC : ${btc}
🥇 XAUUSD : ${gold}
"""
    }

    requests.post(WEBHOOK_URL, json=payload)


while True:

    btc = get_btc()
    gold = get_gold()

    send_discord(btc, gold)

    print("Update sent")

    time.sleep(UPDATE_INTERVAL)
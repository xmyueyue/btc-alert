import os
import requests

TOKEN = os.environ["PUSHPLUS_TOKEN"]
LIMIT = 100000  # 测试用，成功后改成 40000


def get_price(coin_id):
    url = "https://api.coingecko.com/api/v3/simple/price"
    params = {"ids": coin_id, "vs_currencies": "usd"}
    data = requests.get(url, params=params, timeout=20).json()
    return data[coin_id]["usd"]


def send_wechat(title, content):
    r = requests.post(
        "https://www.pushplus.plus/send",
        json={"token": TOKEN, "title": title, "content": content},
        timeout=20,
    )
    print("推送结果", r.json().get("code"))


price = get_price("bitcoin")
print("当前价格", price)
if price < LIMIT:
    send_wechat("BTC 提醒", f"BTC 已跌破 {LIMIT}，现价 {price}")

Python

import json
import math
import urllib.parse
import urllib.request


def test_luno_market():
    url = "https://api.luno.com/api/1/ticker"
    params = urllib.parse.urlencode({"pair": "XBTZAR"})
    request = urllib.request.Request(
        f"{url}?{params}",
        headers={"User-Agent": "CGrunAITrader/1.0"}
    )

    with urllib.request.urlopen(request, timeout=20) as response:
        data = json.loads(response.read().decode("utf-8"))

    if data.get("pair") != "XBTZAR":
        raise ValueError("Incorrect market returned")

    if data.get("status") != "ACTIVE":
        raise ValueError("Bitcoin market is not active")

    price = float(data["last_trade"])
    bid = float(data["bid"])
    ask = float(data["ask"])

    for value in (price, bid, ask):
        if not math.isfinite(value) or value <= 0:
            raise ValueError("Invalid market price received")

    if bid > ask:
        raise ValueError("Invalid bid and ask prices")

    print("CGRUN LUNO CONNECTION: SUCCESS")
    print("Market: BTC/ZAR")
    print(f"Last traded price: R{price:,.2f}")
    print(f"Highest bid: R{bid:,.2f}")
    print(f"Lowest ask: R{ask:,.2f}")
    print("Trading: DISABLED")


if __name__ == "__main__":
    try:
        test_luno_market()
    except Exception as error:
        print("MARKET CONNECTION FAILED")
        print(f"Reason: {error}")
        raise

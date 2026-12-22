Python

import json
import urllib.request
from datetime import datetime, timezone

# CGrun AI Trading Bot
# Version 0.1 - DEMO MODE ONLY

SYMBOL = "BTCUSDT"
INTERVAL = "1h"
STARTING_BALANCE = 1000.00


def get_market_data():
    url = (
        "https://api.binance.com/api/v3/klines"
        f"?symbol={SYMBOL}&interval={INTERVAL}&limit=100"
    )

    request = urllib.request.Request(
        url,
        headers={"User-Agent": "CGrunTradingBot/0.1"}
    )

    with urllib.request.urlopen(request, timeout=15) as response:
        return json.loads(response.read().decode())


def calculate_ema(prices, period):
    multiplier = 2 / (period + 1)
    ema = prices[0]

    for price in prices[1:]:
        ema = (price * multiplier) + (
            ema * (1 - multiplier)
        )

    return ema


def calculate_rsi(prices, period=14):
    changes = [
        prices[i] - prices[i - 1]
        for i in range(1, len(prices))
    ]

    gains = [max(change, 0) for change in changes]
    losses = [max(-change, 0) for change in changes]

    avg_gain = sum(gains[-period:]) / period
    avg_loss = sum(losses[-period:]) / period

    if avg_loss == 0:
        return 100.0

    rs = avg_gain / avg_loss
    return 100 - (100 / (1 + rs))


def analyse_market():
    candles = get_market_data()
    prices = [float(candle[4]) for candle in candles]

    current_price = prices[-1]
    ema_fast = calculate_ema(prices[-50:], 20)
    ema_slow = calculate_ema(prices[-50:], 50)
    rsi = calculate_rsi(prices)

    if ema_fast > ema_slow and 40 < rsi < 70:
        signal = "BUY SIGNAL"
    elif ema_fast < ema_slow and rsi > 30:
        signal = "SELL SIGNAL"
    else:
        signal = "WAIT"

    return current_price, ema_fast, ema_slow, rsi, signal


def main():
    print("=" * 45)
    print("       CGrun AI TRADING BOT")
    print("=" * 45)

    print("MODE: DEMO ONLY")
    print("Market:", SYMBOL)
    print("Time:", datetime.now(timezone.utc))

    try:
        price, fast, slow, rsi, signal = analyse_market()

        print("-" * 45)
        print(f"BTC PRICE: ${price:.2f}")
        print(f"EMA 20: {fast:.2f}")
        print(f"EMA 50: {slow:.2f}")
        print(f"RSI: {rsi:.2f}")
        print("-" * 45)

        print("MARKET ANALYSIS:", signal)
        print("Virtual starting balance:",
              f"${STARTING_BALANCE:.2f}")

        print("-" * 45)
        print("No real trades have been placed.")
        print("Waiting for further development.")

    except Exception as error:
        print("Market data error:", error)


if __name__ == "__main__":
    main()

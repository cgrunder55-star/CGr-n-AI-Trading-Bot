Python

import json
import time
import urllib.parse
import urllib.request

from config import SYMBOL, INTERVAL


BASE_URL = "https://api.luno.com/api/exchange/1/candles"

CANDLE_DURATION = {
    "1h": 3600,
    "4h": 14400,
    "1d": 86400
}


def get_market_data():

    if INTERVAL not in CANDLE_DURATION:
        raise ValueError("Unsupported candle interval")

    duration = CANDLE_DURATION[INTERVAL]

    now = int(time.time() * 1000)
    since = now - (120 * duration * 1000)

    params = urllib.parse.urlencode({
        "pair": SYMBOL,
        "since": since,
        "duration": duration
    })

    url = f"{BASE_URL}?{params}"

    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "CGrunAITrader/1.0"
        }
    )

    with urllib.request.urlopen(
        request,
        timeout=20
    ) as response:

        data = json.loads(
            response.read().decode("utf-8")
        )

    candles = data.get("candles", [])

    if not isinstance(candles, list):
        raise ValueError("Invalid candle data")

    # Only use completed candles.
    completed = [
        candle for candle in candles
        if int(candle["timestamp"])
        + duration * 1000 <= now
    ]

    if len(completed) < 51:
        raise ValueError(
            "Not enough completed candles for analysis"
        )

    return completed


def calculate_ema(prices, period):

    if len(prices) < period:
        raise ValueError("Insufficient EMA data")

    multiplier = 2 / (period + 1)

    ema = sum(prices[:period]) / period

    for price in prices[period:]:
        ema = (
            price * multiplier
            + ema * (1 - multiplier)
        )

    return ema


def calculate_rsi(prices, period=14):

    if len(prices) < period + 1:
        raise ValueError("Insufficient RSI data")

    changes = [
        prices[i] - prices[i - 1]
        for i in range(1, len(prices))
    ]

    gains = [
        max(change, 0)
        for change in changes
    ]

    losses = [
        max(-change, 0)
        for change in changes
    ]

    avg_gain = sum(gains[:period]) / period
    avg_loss = sum(losses[:period]) / period

    for i in range(period, len(changes)):

        avg_gain = (
            avg_gain * (period - 1) + gains[i]
        ) / period

        avg_loss = (
            avg_loss * (period - 1) + losses[i]
        ) / period

    if avg_loss == 0:
        return 100.0 if avg_gain > 0 else 50.0

    rs = avg_gain / avg_loss

    return 100 - (100 / (1 + rs))


def analyse_market():

    candles = get_market_data()

    prices = [
        float(candle["close"])
        for candle in candles
    ]

    if not all(
        price > 0 and price < float("inf")
        for price in prices
    ):
        raise ValueError("Invalid market prices")

    ema_fast = calculate_ema(prices, 20)
    ema_slow = calculate_ema(prices, 50)

    rsi = calculate_rsi(prices, 14)

    return {
        "symbol": SYMBOL,
        "interval": INTERVAL,
        "current_price": prices[-1],
        "ema_fast": ema_fast,
        "ema_slow": ema_slow,
        "rsi": rsi,
        "candles_count": len(candles),
        "last_candle_time": candles[-1]["timestamp"]
    }


if __name__ == "__main__":

    print("CGrün AI Trader - DEMO MODE")

    try:
        market = analyse_market()

        for key, value in market.items():
            print(f"{key}: {value}")

    except Exception as error:
        print("Market analysis error:", error)

Python

class AIEngine:

    def analyse(self, ema_fast, ema_slow, rsi):

        if ema_fast > ema_slow and 40 < rsi < 70:
            return "BUY"

        elif ema_fast < ema_slow and rsi > 30:
            return "SELL"

        else:
            return "HOLD"

    def market_strength(self, ema_fast, ema_slow):

        if ema_fast > ema_slow:
            return "BULLISH"

        elif ema_fast < ema_slow:
            return "BEARISH"

        return "NEUTRAL"

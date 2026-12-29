Python

import math


class AIEngine:

    def __init__(
        self,
        buy_rsi_min=45,
        buy_rsi_max=65,
        sell_rsi_min=35,
        sell_rsi_max=55
    ):

        self.buy_rsi_min = buy_rsi_min
        self.buy_rsi_max = buy_rsi_max
        self.sell_rsi_min = sell_rsi_min
        self.sell_rsi_max = sell_rsi_max

    @staticmethod
    def valid_number(value):

        return (
            isinstance(value, (int, float))
            and not isinstance(value, bool)
            and math.isfinite(value)
        )

    def validate_data(self, ema_fast, ema_slow, rsi):

        if not all(
            self.valid_number(value)
            for value in (ema_fast, ema_slow, rsi)
        ):
            return False

        if ema_fast <= 0 or ema_slow <= 0:
            return False

        if not 0 <= rsi <= 100:
            return False

        return True

    def market_strength(self, ema_fast, ema_slow):

        if not self.valid_number(ema_fast):
            return "UNKNOWN"

        if not self.valid_number(ema_slow):
            return "UNKNOWN"

        if ema_fast <= 0 or ema_slow <= 0:
            return "UNKNOWN"

        if ema_fast > ema_slow:
            return "BULLISH"

        elif ema_fast < ema_slow:
            return "BEARISH"

        return "NEUTRAL"

    def analyse(self, ema_fast, ema_slow, rsi):

        if not self.validate_data(
            ema_fast, ema_slow, rsi
        ):
            return "HOLD"

        strength = self.market_strength(
            ema_fast, ema_slow
        )

        if (
            strength == "BULLISH"
            and self.buy_rsi_min < rsi < self.buy_rsi_max
        ):
            return "BUY"

        if (
            strength == "BEARISH"
            and self.sell_rsi_min < rsi < self.sell_rsi_max
        ):
            return "SELL"

        return "HOLD"

    def analyse_details(self, ema_fast, ema_slow, rsi):

        signal = self.analyse(
            ema_fast, ema_slow, rsi
        )

        strength = self.market_strength(
            ema_fast, ema_slow
        )

        if signal == "BUY":
            reason = "Bullish trend with supportive RSI"

        elif signal == "SELL":
            reason = "Bearish trend with supportive RSI"

        elif strength == "UNKNOWN":
            reason = "Invalid or missing market data"

        elif strength == "NEUTRAL":
            reason = "No clear market direction"

        else:
            reason = "Conditions do not meet trading rules"

        return {
            "signal": signal,
            "market_strength": strength,
            "rsi": rsi if self.valid_number(rsi) else None,
            "reason": reason
        }

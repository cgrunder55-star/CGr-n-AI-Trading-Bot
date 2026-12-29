Python

import math

from config import (
    RISK_PER_TRADE,
    STOP_LOSS_PERCENT,
    TAKE_PROFIT_PERCENT,
    MAX_OPEN_TRADES
)


def valid_number(value):
    return (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and math.isfinite(value)
    )


def calculate_position_size(
    balance,
    entry_price,
    max_allocation=1.0
):
    if not all(valid_number(x) for x in (
        balance, entry_price, max_allocation
    )):
        return 0

    if balance <= 0 or entry_price <= 0:
        return 0

    if not 0 < max_allocation <= 1:
        return 0

    if not valid_number(RISK_PER_TRADE):
        return 0

    if not valid_number(STOP_LOSS_PERCENT):
        return 0

    if not 0 < RISK_PER_TRADE < 1:
        return 0

    if not 0 < STOP_LOSS_PERCENT < 1:
        return 0

    risk_amount = balance * RISK_PER_TRADE
    stop_distance = entry_price * STOP_LOSS_PERCENT

    position_size = risk_amount / stop_distance

    maximum_quantity = (
        balance * max_allocation
    ) / entry_price

    return max(0, min(position_size, maximum_quantity))


def calculate_stop_loss(entry_price, direction):

    if not valid_number(entry_price) or entry_price <= 0:
        return None

    if not valid_number(STOP_LOSS_PERCENT):
        return None

    if not 0 < STOP_LOSS_PERCENT < 1:
        return None

    direction = direction.upper()

    if direction == "BUY":
        return entry_price * (1 - STOP_LOSS_PERCENT)

    if direction == "SELL":
        return entry_price * (1 + STOP_LOSS_PERCENT)

    return None


def calculate_take_profit(entry_price, direction):

    if not valid_number(entry_price) or entry_price <= 0:
        return None

    if not valid_number(TAKE_PROFIT_PERCENT):
        return None

    if not 0 < TAKE_PROFIT_PERCENT < 1:
        return None

    direction = direction.upper()

    if direction == "BUY":
        return entry_price * (1 + TAKE_PROFIT_PERCENT)

    if direction == "SELL":
        return entry_price * (1 - TAKE_PROFIT_PERCENT)

    return None


def can_open_trade(open_trades):

    if not isinstance(open_trades, int):
        return False

    if isinstance(open_trades, bool) or open_trades < 0:
        return False

    return open_trades < MAX_OPEN_TRADES


class RiskManager:

    def __init__(
        self,
        starting_balance,
        max_daily_loss_percent=0.02
    ):

        if not valid_number(starting_balance):
            raise ValueError("Invalid starting balance")

        if starting_balance <= 0:
            raise ValueError("Starting balance must be positive")

        if (
            not valid_number(max_daily_loss_percent)
            or not 0 < max_daily_loss_percent < 1
        ):
            raise ValueError("Invalid daily loss limit")

        self.starting_balance = float(starting_balance)
        self.daily_start_balance = float(starting_balance)

        self.max_daily_loss_percent = max_daily_loss_percent
        self.daily_profit_loss = 0.0
        self.daily_trades = 0

    def record_trade(self, profit):

        if not valid_number(profit):
            raise ValueError("Invalid trade profit")

        self.daily_profit_loss += profit
        self.daily_trades += 1

    def can_trade_today(self):

        maximum_loss = (
            self.daily_start_balance
            * self.max_daily_loss_percent
        )

        return self.daily_profit_loss > -maximum_loss

    def remaining_daily_loss(self):

        maximum_loss = (
            self.daily_start_balance
            * self.max_daily_loss_percent
        )

        return max(
            0.0,
            maximum_loss + self.daily_profit_loss
        )

    def reset_daily_limits(self, current_balance):

        if not valid_number(current_balance) or current_balance <= 0:
            raise ValueError("Invalid current balance")

        self.daily_start_balance = float(current_balance)
        self.daily_profit_loss = 0.0
        self.daily_trades = 0

    def report(self):

        return {
            "daily_start_balance": round(
                self.daily_start_balance, 2
            ),
            "daily_profit_loss": round(
                self.daily_profit_loss, 2
            ),
            "daily_trades": self.daily_trades,
            "remaining_daily_loss": round(
                self.remaining_daily_loss(), 2
            ),
            "trading_allowed": self.can_trade_today()
        }

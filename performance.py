Python

import math


class Performance:

    def __init__(self, starting_balance=1000.0):

        if (
            isinstance(starting_balance, bool)
            or not isinstance(starting_balance, (int, float))
            or not math.isfinite(starting_balance)
            or starting_balance <= 0
        ):
            raise ValueError("Starting balance must be positive")

        self.starting_balance = float(starting_balance)

        self.total_trades = 0
        self.winning_trades = 0
        self.losing_trades = 0
        self.break_even_trades = 0

        self.total_profit = 0.0
        self.gross_profit = 0.0
        self.gross_loss = 0.0

        self.largest_win = 0.0
        self.largest_loss = 0.0

        self.equity = self.starting_balance
        self.peak_equity = self.starting_balance

        self.max_drawdown = 0.0
        self.max_drawdown_percent = 0.0

    def record_trade(self, profit):

        if (
            isinstance(profit, bool)
            or not isinstance(profit, (int, float))
            or not math.isfinite(profit)
        ):
            raise ValueError("Profit must be a valid number")

        profit = float(profit)

        self.total_trades += 1
        self.total_profit += profit
        self.equity += profit

        if profit > 0:

            self.winning_trades += 1
            self.gross_profit += profit
            self.largest_win = max(self.largest_win, profit)

        elif profit < 0:

            self.losing_trades += 1
            self.gross_loss += abs(profit)
            self.largest_loss = min(self.largest_loss, profit)

        else:
            self.break_even_trades += 1

        self.peak_equity = max(self.peak_equity, self.equity)

        drawdown = self.peak_equity - self.equity

        drawdown_percent = (
            (drawdown / self.peak_equity) * 100
            if self.peak_equity > 0 else 0
        )

        self.max_drawdown = max(self.max_drawdown, drawdown)
        self.max_drawdown_percent = max(
            self.max_drawdown_percent,
            drawdown_percent
        )

    def win_rate(self):

        if self.total_trades == 0:
            return 0.0

        return (
            self.winning_trades / self.total_trades
        ) * 100

    def average_win(self):

        if self.winning_trades == 0:
            return 0.0

        return self.gross_profit / self.winning_trades

    def average_loss(self):

        if self.losing_trades == 0:
            return 0.0

        return self.gross_loss / self.losing_trades

    def profit_factor(self):

        if self.gross_loss == 0:
            return None if self.gross_profit == 0 else float("inf")

        return self.gross_profit / self.gross_loss

    def report(self):

        return {
            "starting_balance": round(self.starting_balance, 2),
            "current_equity": round(self.equity, 2),
            "total_trades": self.total_trades,
            "winning_trades": self.winning_trades,
            "losing_trades": self.losing_trades,
            "break_even_trades": self.break_even_trades,
            "win_rate": round(self.win_rate(), 2),
            "total_profit": round(self.total_profit, 2),
            "gross_profit": round(self.gross_profit, 2),
            "gross_loss": round(self.gross_loss, 2),
            "average_win": round(self.average_win(), 2),
            "average_loss": round(self.average_loss(), 2),
            "largest_win": round(self.largest_win, 2),
            "largest_loss": round(self.largest_loss, 2),
            "profit_factor": self.profit_factor(),
            "max_drawdown": round(self.max_drawdown, 2),
            "max_drawdown_percent": round(
                self.max_drawdown_percent, 2
            )
        }

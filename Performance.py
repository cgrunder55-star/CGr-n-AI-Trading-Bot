Python

class Performance:

    def __init__(self):
        self.total_trades = 0
        self.winning_trades = 0
        self.losing_trades = 0
        self.total_profit = 0.0

    def record_trade(self, profit):

        self.total_trades += 1
        self.total_profit += profit

        if profit > 0:
            self.winning_trades += 1

        elif profit < 0:
            self.losing_trades += 1

    def win_rate(self):

        if self.total_trades == 0:
            return 0

        return (
            self.winning_trades /
            self.total_trades
        ) * 100

    def report(self):

        return {
            "total_trades": self.total_trades,
            "winning_trades": self.winning_trades,
            "losing_trades": self.losing_trades,
            "win_rate": round(self.win_rate(), 2),
            "total_profit": round(self.total_profit, 2)
        }

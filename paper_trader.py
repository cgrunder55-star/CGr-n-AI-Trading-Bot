Python

import math


class PaperTrader:

    def __init__(self, starting_balance, fee_rate=0.001):
        if not self._valid_number(starting_balance) or starting_balance <= 0:
            raise ValueError("Starting balance must be positive")

        if not self._valid_number(fee_rate) or not 0 <= fee_rate < 1:
            raise ValueError("Invalid trading fee rate")

        self.starting_balance = float(starting_balance)
        self.balance = float(starting_balance)
        self.fee_rate = float(fee_rate)

        self.position = None
        self.trade_history = []

    @staticmethod
    def _valid_number(value):
        return (
            isinstance(value, (int, float))
            and not isinstance(value, bool)
            and math.isfinite(value)
        )

    def buy(self, price, quantity):

        if not self._valid_number(price) or price <= 0:
            return "Invalid purchase price"

        if not self._valid_number(quantity) or quantity <= 0:
            return "Invalid quantity"

        if self.position is not None:
            return "Position already open"

        cost = price * quantity
        fee = cost * self.fee_rate
        total_cost = cost + fee

        if total_cost > self.balance:
            return "Insufficient balance"

        self.balance -= total_cost

        self.position = {
            "type": "BUY",
            "entry_price": price,
            "quantity": quantity,
            "entry_fee": fee,
            "total_cost": total_cost
        }

        return "DEMO BUY EXECUTED"

    def sell(self, price):

        if not self._valid_number(price) or price <= 0:
            return "Invalid selling price"

        if self.position is None:
            return "No open position"

        quantity = self.position["quantity"]
        entry_price = self.position["entry_price"]

        proceeds = price * quantity
        exit_fee = proceeds * self.fee_rate
        net_proceeds = proceeds - exit_fee

        total_cost = self.position["total_cost"]
        profit = net_proceeds - total_cost

        self.balance += net_proceeds

        self.trade_history.append({
            "entry": entry_price,
            "exit": price,
            "quantity": quantity,
            "entry_fee": self.position["entry_fee"],
            "exit_fee": exit_fee,
            "profit": profit
        })

        self.position = None

        return f"DEMO SELL EXECUTED | Net Profit: {profit:.2f}"

    def get_balance(self):
        return self.balance

    def get_unrealized_profit(self, current_price):

        if self.position is None:
            return 0.0

        if not self._valid_number(current_price) or current_price <= 0:
            return 0.0

        quantity = self.position["quantity"]
        entry_cost = self.position["total_cost"]

        current_value = current_price * quantity
        exit_fee = current_value * self.fee_rate

        return current_value - exit_fee - entry_cost

    def get_equity(self, current_price=None):

        if self.position is None:
            return self.balance

        if current_price is None:
            current_price = self.position["entry_price"]

        return (
            self.balance
            + current_price * self.position["quantity"]
        )

    def get_total_profit(self):

        return (
            self.balance
            - self.starting_balance
            + sum(
                trade["profit"]
                for trade in self.trade_history
            )
        )

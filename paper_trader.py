Python

class PaperTrader:

    def __init__(self, starting_balance):
        self.balance = starting_balance
        self.position = None
        self.trade_history = []

    def buy(self, price, quantity):
        cost = price * quantity

        if self.position is not None:
            return "Position already open"

        if cost > self.balance:
            return "Insufficient balance"

        self.balance -= cost

        self.position = {
            "type": "BUY",
            "entry_price": price,
            "quantity": quantity
        }

        return "DEMO BUY EXECUTED"

    def sell(self, price):
        if self.position is None:
            return "No open position"

        quantity = self.position["quantity"]
        entry_price = self.position["entry_price"]

        proceeds = price * quantity
        profit = (price - entry_price) * quantity

        self.balance += proceeds

        self.trade_history.append({
            "entry": entry_price,
            "exit": price,
            "profit": profit
        })

        self.position = None

        return f"DEMO SELL EXECUTED | Profit: {profit:.2f}"

    def get_balance(self):
        return self.balance

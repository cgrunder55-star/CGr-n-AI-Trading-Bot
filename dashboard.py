Python

class Dashboard:

    def display(self, balance, signal, performance, position=None):

        print("\n" + "=" * 40)
        print("       CGrün AI TRADING BOT")
        print("=" * 40)

        print(f"Account Balance: {balance:.2f}")
        print(f"Trading Signal: {signal}")

        if position:
            print(f"Open Position: {position}")
        else:
            print("Open Position: None")

        print("-" * 40)
        print("PERFORMANCE")

        print(f"Total Trades: {performance['total_trades']}")
        print(f"Winning Trades: {performance['winning_trades']}")
        print(f"Losing Trades: {performance['losing_trades']}")
        print(f"Win Rate: {performance['win_rate']}%")
        print(f"Total Profit/Loss: {performance['total_profit']:.2f}")

        print("=" * 40)

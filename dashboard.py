Python

class Dashboard:

    def display(
        self,
        balance,
        signal,
        performance,
        position=None,
        market_price=None,
        risk_report=None
    ):

        print("\n" + "=" * 48)
        print("          CGrün AI TRADER")
        print("=" * 48)

        print("MODE: DEMO ONLY")
        print(f"Account Balance: R{balance:.2f}")

        if market_price is not None:
            print(f"Market Price: R{market_price:.2f}")

        print(f"Trading Signal: {signal}")

        print("-" * 48)
        print("OPEN POSITION")

        if position:
            print(f"Direction: {position.get('type', 'UNKNOWN')}")
            print(
                f"Entry Price: {position.get('entry_price', 0):.4f}"
            )
            print(
                f"Quantity: {position.get('quantity', 0):.6f}"
            )
        else:
            print("No open position")

        print("-" * 48)
        print("PERFORMANCE")

        print(f"Total Trades: {performance.get('total_trades', 0)}")
        print(
            f"Winning Trades: {performance.get('winning_trades', 0)}"
        )
        print(
            f"Losing Trades: {performance.get('losing_trades', 0)}"
        )
        print(f"Win Rate: {performance.get('win_rate', 0):.2f}%")

        print(
            f"Total Profit/Loss: R{performance.get('total_profit', 0):.2f}"
        )

        print(
            f"Maximum Drawdown: R{performance.get('max_drawdown', 0):.2f}"
        )

        print("-" * 48)

        if risk_report:
            print("RISK MANAGEMENT")
            print(
                "Daily P/L: R"
                f"{risk_report.get('daily_profit_loss', 0):.2f}"
            )
            print(
                "Remaining Daily Loss Limit: R"
                f"{risk_report.get('remaining_daily_loss', 0):.2f}"
            )
            print(
                "Trading Allowed:",
                risk_report.get('trading_allowed', False)
            )

        print("=" * 48)
        print("NO REAL MONEY IS BEING TRADED")
        print("=" * 48)

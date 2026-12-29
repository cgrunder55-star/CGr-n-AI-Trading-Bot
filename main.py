Python

import time
from datetime import datetime, timezone

from config import (
    STARTING_BALANCE,
    SYMBOL,
    INTERVAL,
    TRADING_MODE
)

from trading_bot import analyse_market
from ai_engine import AIEngine
from paper_trader import PaperTrader
from performance import Performance
from risk_management import (
    RiskManager,
    calculate_position_size,
    calculate_stop_loss,
    calculate_take_profit,
    can_open_trade
)
from dashboard import Dashboard


CHECK_INTERVAL = 60


def main():

    if TRADING_MODE != "DEMO":
        raise RuntimeError("Only DEMO trading is permitted")

    print("=" * 48)
    print("          CGrün AI TRADER")
    print("          DEMO MODE ONLY")
    print("=" * 48)

    trader = PaperTrader(STARTING_BALANCE)
    ai = AIEngine()
    performance = Performance(STARTING_BALANCE)
    risk = RiskManager(STARTING_BALANCE)
    dashboard = Dashboard()

    last_entry_candle = None
    current_day = datetime.now(timezone.utc).date()

    while True:

        try:
            today = datetime.now(timezone.utc).date()

            if today != current_day:
                risk.reset_daily_limits(trader.get_balance())
                current_day = today

            market = analyse_market()

            if market is None:
                print("Waiting for market data...")
                time.sleep(CHECK_INTERVAL)
                continue

            price = market["current_price"]

            fast = market["ema_fast"]
            slow = market["ema_slow"]
            rsi = market["rsi"]

            candle_time = market["last_candle_time"]

            signal = ai.analyse(fast, slow, rsi)

            position = trader.position

            # Manage an existing BUY position.
            if position is not None:

                stop_loss = position["stop_loss"]
                take_profit = position["take_profit"]

                exit_reason = None

                if price <= stop_loss:
                    exit_reason = "STOP LOSS"

                elif price >= take_profit:
                    exit_reason = "TAKE PROFIT"

                elif signal == "SELL":
                    exit_reason = "AI SELL SIGNAL"

                if exit_reason:

                    result = trader.sell(price)

                    print("\nPOSITION CLOSED:", exit_reason)
                    print(result)

                    closed_trade = trader.trade_history[-1]
                    profit = closed_trade["profit"]

                    performance.record_trade(profit)
                    risk.record_trade(profit)

            # Open a new BUY position.
            if (
                trader.position is None
                and signal == "BUY"
                and candle_time != last_entry_candle
                and risk.can_trade_today()
                and can_open_trade(0)
            ):

                balance = trader.get_balance()

                quantity = calculate_position_size(
                    balance,
                    price
                )

                if quantity > 0:

                    result = trader.buy(price, quantity)

                    if result == "DEMO BUY EXECUTED":

                        trader.position["stop_loss"] = (
                            calculate_stop_loss(price, "BUY")
                        )

                        trader.position["take_profit"] = (
                            calculate_take_profit(price, "BUY")
                        )

                        last_entry_candle = candle_time

                        print("\nNEW DEMO BUY")
                        print("Entry:", price)
                        print("Quantity:", quantity)
                        print(
                            "Stop loss:",
                            trader.position["stop_loss"]
                        )
                        print(
                            "Take profit:",
                            trader.position["take_profit"]
                        )

                    else:
                        print("BUY rejected:", result)

            elif (
                signal == "BUY"
                and not risk.can_trade_today()
            ):
                print("Daily loss limit reached. Trading paused.")

            dashboard.display(
                trader.get_balance(),
                signal,
                performance.report(),
                trader.position,
                market_price=price,
                risk_report=risk.report()
            )

            print("Market:", SYMBOL, INTERVAL)
            print("Last completed candle:", candle_time)
            print("Next check in", CHECK_INTERVAL, "seconds")

            time.sleep(CHECK_INTERVAL)

        except KeyboardInterrupt:
            print("\nCGrün AI Trader stopped.")
            print("Final balance:", trader.get_balance())
            print("Performance:", performance.report())
            break

        except Exception as error:
            print("\nSYSTEM ERROR:", error)
            print("Retrying in 60 seconds...")
            time.sleep(CHECK_INTERVAL)


if __name__ == "__main__":
    main()

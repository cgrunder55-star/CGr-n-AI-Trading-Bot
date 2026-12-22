Python

import time

from config import STARTING_BALANCE, SYMBOL, INTERVAL
from trading_bot import analyse_market
from ai_engine import AIEngine
from paper_trader import PaperTrader
from performance import Performance
from dashboard import Dashboard


def main():

    print("Starting CGrün AI Trading Bot...")

    trader = PaperTrader(STARTING_BALANCE)
    ai = AIEngine()
    performance = Performance()
    dashboard = Dashboard()

    while True:

        try:
            market = analyse_market()

            if market is None:
                print("Waiting for market data...")
                time.sleep(60)
                continue

            signal = ai.analyse(
                market["ema_fast"],
                market["ema_slow"],
                market["rsi"]
            )

            print("Market:", SYMBOL, INTERVAL)
            print("Signal:", signal)

            dashboard.display(
                trader.get_balance(),
                signal,
                performance.report(),
                trader.position
            )

            time.sleep(60)

        except KeyboardInterrupt:
            print("Trading bot stopped.")
            break

        except Exception as error:
            print("Error:", error)
            time.sleep(60)


if __name__ == "__main__":
    main()

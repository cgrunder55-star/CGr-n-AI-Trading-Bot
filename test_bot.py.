Python

import unittest

from ai_engine import AIEngine
from paper_trader import PaperTrader
from performance import Performance
from risk_management import (
    calculate_position_size,
    calculate_stop_loss,
    calculate_take_profit,
    can_open_trade,
    RiskManager,
)


class TestCGrunTradingBot(unittest.TestCase):

    def test_demo_buy_and_sell(self):
        trader = PaperTrader(1000.00)

        result = trader.buy(100.00, 2)

        self.assertEqual(result, "DEMO BUY EXECUTED")
        self.assertAlmostEqual(trader.get_balance(), 799.80, places=2)

        result = trader.sell(110.00)

        self.assertIn("DEMO SELL EXECUTED", result)
        self.assertAlmostEqual(trader.get_balance(), 1019.58, places=2)

    def test_position_size(self):
        quantity = calculate_position_size(1000.00, 100.00)

        self.assertAlmostEqual(quantity, 5.0, places=5)

    def test_stop_loss(self):
        stop = calculate_stop_loss(100.00, "BUY")

        self.assertAlmostEqual(stop, 98.00, places=2)

    def test_take_profit(self):
        target = calculate_take_profit(100.00, "BUY")

        self.assertAlmostEqual(target, 104.00, places=2)

    def test_maximum_open_trades(self):
        self.assertTrue(can_open_trade(0))
        self.assertFalse(can_open_trade(1))

    def test_ai_buy_signal(self):
        ai = AIEngine()

        signal = ai.analyse(110.00, 100.00, 55.0)

        self.assertEqual(signal, "BUY")

    def test_ai_sell_signal(self):
        ai = AIEngine()

        signal = ai.analyse(90.00, 100.00, 45.0)

        self.assertEqual(signal, "SELL")

    def test_ai_hold_signal(self):
        ai = AIEngine()

        signal = ai.analyse(100.00, 100.00, 50.0)

        self.assertEqual(signal, "HOLD")

    def test_performance_tracking(self):
        performance = Performance(1000.00)

        performance.record_trade(20.00)
        performance.record_trade(-10.00)

        report = performance.report()

        self.assertEqual(report["total_trades"], 2)
        self.assertAlmostEqual(report["total_profit"], 10.00, places=2)

    def test_daily_loss_limit(self):
        risk = RiskManager(1000.00)

        self.assertTrue(risk.can_trade_today())

        risk.record_trade(-21.00)

        self.assertFalse(risk.can_trade_today())


if __name__ == "__main__":
    unittest.main()

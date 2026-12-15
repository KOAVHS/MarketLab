import unittest

from marketlab.core.engine import MarketLabEngine
from marketlab.core.status import SystemState

class TestMarketLabEngine(unittest.TestCase):
    def test_engine_starts(self):
        engine = MarketLabEngine()

        engine.start()

        self.assertEqual(
            engine.status.state,
            SystemState.RUNNING
        )


    def test_engine_stops(self):

        engine = MarketLabEngine()

        engine.start()
        engine.stop()

        self.assertEqual(
            engine.status.state,
            SystemState.STOPPED
        )

if __name__ == "__main__":
    unittest.main()
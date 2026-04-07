import unittest
from src.stat_engine import StatEngine

class TestStatEngine(unittest.TestCase):

    def setUp(self):
        self.engine = StatEngine()

    def test_mean(self):
        self.assertEqual(self.engine.mean([1,2,3]), 2)

    def test_median_even(self):
        self.assertEqual(self.engine.median([1,2,3,4]), 2.5)

    def test_median_odd(self):
        self.assertEqual(self.engine.median([1,2,3]), 2)

    def test_empty(self):
        self.assertIsNone(self.engine.mean([]))

    def test_variance(self):
        self.assertAlmostEqual(self.engine.variance([1,2,3]), 1.0)

if __name__ == '__main__':
    unittest.main()
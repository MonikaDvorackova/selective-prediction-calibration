import unittest
from main import evaluate
class Regression(unittest.TestCase):
    def test_invalid(self):
        for y,p,t in [([2],[.5],[0]),([1],[.5],[2]),([1],[float('nan')],[0])]:
            with self.assertRaises(ValueError): evaluate(y,p,t)
    def test_valid(self):
        self.assertEqual(evaluate([1],[1])['brier'],0)

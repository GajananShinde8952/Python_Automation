import unittest
import calculator


class TestCalculator(unittest.TestCase):
    def test_add(self):
        result=calculator.calc_add(10,20)
        self.assertEqual(result,30)

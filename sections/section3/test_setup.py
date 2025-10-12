import unittest

class Calculator:
    def add(self, a, b): return a + b
    def sub(self, a, b): return a - b

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calc = Calculator()
    def tearDown(self):
        del self.calc
    def test_add(self):
        self.assertEqual(self.calc.add(2, 5), 7)
    def test_sub(self):
        self.assertEqual(self.calc.sub(10, 4), 6)

if __name__ == '__main__':
    unittest.main()

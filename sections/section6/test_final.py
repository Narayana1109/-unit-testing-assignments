import unittest

def power(a, b): return a ** b

class TestPower(unittest.TestCase):
    def test_square(self): self.assertEqual(power(3, 2), 9)
    def test_cube(self): self.assertEqual(power(2, 3), 8)

if __name__ == '__main__':
    unittest.main()

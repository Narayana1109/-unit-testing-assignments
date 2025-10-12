import unittest

def add(a, b): return a + b
def subtract(a, b): return a - b

class TestMath(unittest.TestCase):
    def test_add(self): self.assertEqual(add(5, 3), 8)
    def test_subtract(self): self.assertEqual(subtract(10, 5), 5)
    def test_add_negative(self): self.assertEqual(add(-2, 2), 0)

if __name__ == '__main__':
    unittest.main()

import unittest

# imagine this comes from another file
def multiply(a, b): return a * b

class TestMultiply(unittest.TestCase):
    def test_positive(self): self.assertEqual(multiply(3, 4), 12)
    def test_zero(self): self.assertEqual(multiply(0, 5), 0)

if __name__ == '__main__':
    unittest.main()

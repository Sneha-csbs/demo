import unittest

import demo2.demo as demo


class DemoTest(unittest.TestCase):
    def test_add(self):
        self.assertEqual(demo.add(2, 3), 5)
        self.assertEqual(demo.add(-1, 1), 0)

    def test_subtract(self):
        self.assertEqual(demo.subtract(5, 2), 3)
        self.assertEqual(demo.subtract(2, 5), -3)

    def test_multiply(self):
        self.assertEqual(demo.multiply(2, 3), 6)
        self.assertEqual(demo.multiply(-1, 5), -5)

    def test_divide(self):
        self.assertEqual(demo.divide(6, 3), 2.0)
        self.assertAlmostEqual(demo.divide(1, 3), 0.3333333333333333)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            demo.divide(5, 0)


if __name__ == "__main__":
    unittest.main()

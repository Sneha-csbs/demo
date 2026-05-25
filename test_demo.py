import unittest

import demo


class DemoTest(unittest.TestCase):
    def test_add(self):
        self.assertEqual(demo.add(2, 3), 5)
        self.assertEqual(demo.add(-1, 1), 0)

    def test_multiply(self):
        self.assertEqual(demo.multiply(2, 3), 6)
        self.assertEqual(demo.multiply(-1, 5), -5)


if __name__ == "__main__":
    unittest.main()

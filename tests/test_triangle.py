import unittest

import triangle


class TriangleTestCase(unittest.TestCase):
    def test_area_zero(self):
        self.assertEqual(triangle.area(10, 0), 0)

    def test_area_general(self):
        self.assertEqual(triangle.area(6, 4), 12)

    def test_perimeter_general(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)

    def test_perimeter_equilateral(self):
        self.assertEqual(triangle.perimeter(2, 2, 2), 6)


if __name__ == "__main__":
    unittest.main()

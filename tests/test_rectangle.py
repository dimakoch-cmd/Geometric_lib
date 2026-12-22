import unittest

import rectangle


class RectangleTestCase(unittest.TestCase):
    def test_area_zero(self):
        self.assertEqual(rectangle.area(10, 0), 0)

    def test_area_square(self):
        self.assertEqual(rectangle.area(10, 10), 100)

    def test_area_general(self):
        self.assertEqual(rectangle.area(3, 4), 12)

    def test_perimeter_zero(self):
        self.assertEqual(rectangle.perimeter(0, 0), 0)

    def test_perimeter_general(self):
        self.assertEqual(rectangle.perimeter(3, 4), 14)

    def test_perimeter_square(self):
        self.assertEqual(rectangle.perimeter(5, 5), 20)


if __name__ == "__main__":
    unittest.main()

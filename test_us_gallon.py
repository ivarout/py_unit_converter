import unittest

from unit_converter import unit_conversion_factor


class USGallonTests(unittest.TestCase):
    def test_gallon_to_liters(self):
        self.assertAlmostEqual(unit_conversion_factor("gal", "l"), 3.785411784, places=9)

    def test_liters_to_gallons(self):
        self.assertAlmostEqual(unit_conversion_factor("l", "gal"), 1 / 3.785411784)

    def test_quarts_per_gallon(self):
        self.assertAlmostEqual(unit_conversion_factor("gal", "qt"), 4)

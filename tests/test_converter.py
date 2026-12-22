import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from converter import convert

class ConverterTests(unittest.TestCase):
    def test_conversions(self):
        self.assertAlmostEqual(convert(100, "cm", "m"), 1)
        self.assertAlmostEqual(convert(0, "C", "F"), 32)
        self.assertAlmostEqual(convert(1, "bar", "kPa"), 100)
    def test_rejects_dimension_mismatch_nan_and_absolute_zero(self):
        for args in ((1, "m", "Pa"), (float("nan"), "m", "cm"), (-1, "K", "C")):
            with self.assertRaises(ValueError): convert(*args)

if __name__ == "__main__": unittest.main()

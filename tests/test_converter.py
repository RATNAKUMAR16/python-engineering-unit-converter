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
    def test_rejects_dimension_mismatch_and_nan(self):
        with self.assertRaises(ValueError): convert(1, "m", "Pa")
        with self.assertRaises(ValueError): convert(float("nan"), "m", "cm")

if __name__ == "__main__": unittest.main()

"""Run with python3 tests/test_increasing.py from the repository root."""
from pathlib import Path
import subprocess
import tempfile
import unittest


class IncreasingDigits(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        directory = tempfile.TemporaryDirectory()
        cls.addClassCleanup(directory.cleanup)
        cls.program = Path(directory.name) / "digits"
        source = Path(__file__).resolve().parents[1] / "p1.cpp"
        subprocess.run(["g++", "-std=c++17", "-Wall", "-Wextra", "-pedantic",
                        source, "-o", cls.program], check=True)

    def classify(self, value):
        return subprocess.run([self.program], input=value, text=True,
                              capture_output=True, timeout=3)

    def test_numbers(self):
        for value in [*map(str, range(1000)), "  00129  ", "000", "123456789",
                      "1234567890", "9" * 100, "0" * 100 + "123"]:
            with self.subTest(value=value):
                digits = str(int(value))
                increasing = digits == "".join(sorted(set(digits)))
                expected = "Strictly Increasing Number" if increasing else "Not a Strictly Increasing Number"
                result = self.classify(value + "\n")
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout, expected + "\n")

    def test_invalid_input(self):
        for value in ["", "\n", "   ", "-1", "1.5", "12x", "1 2", "abc"]:
            with self.subTest(value=value):
                result = self.classify(value)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(result.stdout, "")
                self.assertTrue(result.stderr.strip())


if __name__ == "__main__":
    unittest.main()

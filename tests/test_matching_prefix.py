"""Run python3 tests/test_matching_prefix.py with g++ on PATH."""
import os
from pathlib import Path
import subprocess
import tempfile
import unittest


class MatchingPrefix(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        directory = tempfile.TemporaryDirectory()
        cls.addClassCleanup(directory.cleanup)
        cls.program = Path(directory.name) / "prefix"
        source = Path(__file__).resolve().parents[1] / "p3.cpp"
        subprocess.run(["g++", "-std=c++17", "-Wall", "-Wextra", "-pedantic",
                        source, "-o", cls.program], check=True)

    def run_case(self, value):
        return subprocess.run([self.program], input=value, capture_output=True,
                              text=True, timeout=2)

    def test_against_reversal(self):
        cases = ["0000", "00121", "12341", "123421", "120021", "1000",
                 "9" * 10000, "1" * 5000 + "23" + "1" * 5000]
        for value in [*map(str, range(1000)), *cases]:
            with self.subTest(length=len(value), prefix=value[:10]):
                digits = value.lstrip("0") or "0"
                expected = len(os.path.commonprefix([digits, digits[::-1]]))
                result = self.run_case(value + "\n")
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout, f"output : {expected}\n")

    def test_invalid_input(self):
        for value in ["", "  ", "-3", "2.5", "1x", "abc"]:
            with self.subTest(value=value):
                result = self.run_case(value)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(result.stdout, "")
                self.assertTrue(result.stderr.strip())


if __name__ == "__main__":
    unittest.main()

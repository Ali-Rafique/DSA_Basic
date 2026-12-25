"""Run with python3 tests/test_diamond.py (requires g++ and Python 3.7+)."""

from pathlib import Path
import subprocess
import tempfile
import unittest


class DiamondTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.binary = Path(cls.temp.name) / "diamond"
        source = Path(__file__).resolve().parents[1] / "p4.cpp"
        subprocess.run(["g++", "-std=c++17", "-Wall", "-Wextra", "-Werror",
                        "-pedantic", str(source), "-o", str(cls.binary)], check=True)

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def draw(self, value):
        return subprocess.run([str(self.binary)], input=value, text=True,
                              capture_output=True, timeout=3)

    def test_all_heights(self):
        for height in range(1, 101):
            with self.subTest(height=height):
                result = self.draw(f"{height}\n")
                self.assertEqual(result.returncode, 0, result.stderr)
                upper = [" " * (height - n) + " ".join("*" * n)
                         for n in range(1, height + 1)]
                self.assertEqual(result.stdout.splitlines(), upper + upper[-2::-1])

    def test_invalid_input(self):
        for value in ("", "0", "-1", "101", "abc", "3.5", "2abc", "1e2", "9" * 50):
            with self.subTest(value=value):
                result = self.draw(value)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(result.stdout, "")
                self.assertTrue(result.stderr.strip())


if __name__ == "__main__":
    unittest.main()

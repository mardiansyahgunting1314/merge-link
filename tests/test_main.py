import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from main import PlotUrlGenerator  # noqa: E402


class PlotUrlGeneratorTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.input = Path(tmp.name) / "in.csv"
        self.output = Path(tmp.name) / "out.csv"

    def test_adds_urls_and_keeps_leading_zeros(self):
        self.input.write_text("Plot ID,Name\n007,a\n,b\n")
        frame = PlotUrlGenerator(base_url="https://example.com/{}").generate(
            self.input, self.output)
        self.assertEqual(list(frame["Generated URL"]), ["https://example.com/007", ""])
        self.assertIn("007", self.output.read_text())

    def test_missing_column(self):
        self.input.write_text("Other\n1\n")
        with self.assertRaisesRegex(ValueError, "Plot ID"):
            PlotUrlGenerator().generate(self.input, self.output)
        self.assertFalse(self.output.exists())

    def test_refuses_to_overwrite_input(self):
        self.input.write_text("Plot ID\n1\n")
        with self.assertRaises(ValueError):
            PlotUrlGenerator().generate(self.input, self.input)


if __name__ == "__main__":
    unittest.main()

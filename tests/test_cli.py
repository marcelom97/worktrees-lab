import io
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from estimate.cli import main
from estimate.render import euros

KITCHEN = str(Path(__file__).parent.parent / "examples" / "kitchen.json")


class CliTest(unittest.TestCase):
    def test_kitchen_example_prints_totals(self):
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(main([KITCHEN]), 0)
        text = out.getvalue()
        self.assertIn("1,665.00 EUR", text)
        self.assertIn("316.35 EUR", text)
        self.assertIn("1,981.35 EUR", text)

    def test_discount_line_only_when_discounted(self):
        out = io.StringIO()
        with redirect_stdout(out):
            main([KITCHEN])
        self.assertNotIn("Discount", out.getvalue())
        out = io.StringIO()
        with redirect_stdout(out):
            main([KITCHEN, "--discount", "10"])
        self.assertIn("Discount", out.getvalue())
        self.assertIn("1,783.22 EUR", out.getvalue())

    def test_euros_formats_cents(self):
        self.assertEqual(euros(5), "0.05 EUR")
        self.assertEqual(euros(123456), "1,234.56 EUR")


if __name__ == "__main__":
    unittest.main()

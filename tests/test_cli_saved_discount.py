import io
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from estimate.cli import main

BATHROOM = str(Path(__file__).parent.parent / "data" / "estimates" / "bathroom.json")


def run(*args):
    out = io.StringIO()
    with redirect_stdout(out):
        main([BATHROOM, *args])
    return out.getvalue()


class SavedDiscountTest(unittest.TestCase):
    def test_uses_the_discount_saved_in_the_file(self):
        text = run()
        self.assertIn("Discount (10%)", text)
        self.assertIn("1,744.66 EUR", text)

    def test_option_overrides_the_saved_discount(self):
        text = run("--discount", "0")
        self.assertNotIn("Discount", text)
        self.assertIn("1,938.51 EUR", text)

import unittest

from estimate.pricing import LineItem, subtotal_cents, total_cents, total_vat_cents


class PricingTest(unittest.TestCase):
    def test_subtotal_adds_line_totals(self):
        items = [LineItem("Wall tiles", 12, 4250), LineItem("Sink and tap", 1, 38900)]
        self.assertEqual(subtotal_cents(items), 89900)

    def test_vat_is_rounded_per_line(self):
        items = [LineItem("Screw", 1, 3)] * 3
        self.assertEqual(total_vat_cents(items), 3)

    def test_total_is_subtotal_plus_vat(self):
        items = [LineItem("Wall tiles", 12, 4250), LineItem("Sink and tap", 1, 38900)]
        self.assertEqual(total_cents(items), 89900 + 17081)

    def test_each_line_can_have_its_own_vat_rate(self):
        items = [LineItem("Tiles", 10, 1000, 19), LineItem("Paint", 2, 1500, 7)]
        self.assertEqual(total_vat_cents(items), 1900 + 210)


if __name__ == "__main__":
    unittest.main()

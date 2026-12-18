import unittest

from estimate.pricing import LineItem, discount_cents, subtotal_cents, total_cents, vat_cents


class PricingTest(unittest.TestCase):
    def test_subtotal_adds_line_totals(self):
        items = [LineItem("Wall tiles", 12, 4250), LineItem("Sink and tap", 1, 38900)]
        self.assertEqual(subtotal_cents(items), 89900)

    def test_vat_is_rounded_once_on_the_subtotal(self):
        items = [LineItem("Screw", 1, 3)] * 3
        self.assertEqual(vat_cents(subtotal_cents(items)), 2)

    def test_total_is_subtotal_plus_vat(self):
        items = [LineItem("Wall tiles", 12, 4250), LineItem("Sink and tap", 1, 38900)]
        self.assertEqual(total_cents(items), 89900 + 17081)

    def test_discount_zero_changes_nothing(self):
        items = [LineItem("Wall tiles", 12, 4250), LineItem("Sink and tap", 1, 38900)]
        self.assertEqual(total_cents(items, discount=0), total_cents(items))

    def test_discount_ten_percent_on_kitchen(self):
        items = [LineItem("Kitchen", 1, 166500)]
        self.assertEqual(discount_cents(166500, 10), 16650)
        self.assertEqual(total_cents(items, discount=10), 178322)

    def test_discount_hundred_percent_is_free(self):
        self.assertEqual(total_cents([LineItem("Kitchen", 1, 166500)], discount=100), 0)

    def test_discount_rounds_half_up(self):
        self.assertEqual(discount_cents(5, 10), 1)

    def test_invalid_discount_raises(self):
        for bad in (-1, 101):
            with self.assertRaises(ValueError):
                total_cents([LineItem("Kitchen", 1, 100)], discount=bad)


if __name__ == "__main__":
    unittest.main()

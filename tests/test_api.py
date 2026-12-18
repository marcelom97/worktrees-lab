import json
import threading
import unittest
import urllib.error
import urllib.request
from pathlib import Path

from estimate.api import estimate, make_server

KITCHEN = json.loads((Path(__file__).parent.parent / "examples" / "kitchen.json").read_text(encoding="utf-8"))


class EstimateFunctionTest(unittest.TestCase):
    def test_kitchen_with_ten_percent_discount(self):
        result = estimate({**KITCHEN, "discount": 10})
        self.assertEqual(result["subtotal_cents"], 166500)
        self.assertEqual(result["discount_cents"], 16650)
        self.assertEqual(result["vat_cents"], 28472)
        self.assertEqual(result["total_cents"], 178322)
        self.assertEqual(result["formatted"]["total"], "1,783.22 EUR")

    def test_zero_discount_matches_plain_total(self):
        result = estimate({**KITCHEN, "discount": 0})
        self.assertEqual(result["discount_cents"], 0)
        self.assertEqual(result["total_cents"], 198135)

    def test_discount_defaults_to_zero(self):
        self.assertEqual(estimate(KITCHEN)["total_cents"], 198135)

    def test_full_discount_is_free(self):
        self.assertEqual(estimate({**KITCHEN, "discount": 100})["total_cents"], 0)

    def test_invalid_discounts_raise(self):
        for bad in (-1, 101, 10.5, "10", True, None):
            with self.subTest(discount=bad), self.assertRaises(ValueError):
                estimate({**KITCHEN, "discount": bad})

    def test_invalid_items_raise(self):
        cases = [
            {},
            {"items": "nope"},
            {"items": [{"description": "x", "quantity": 1}]},
            {"items": [{"description": "x", "quantity": -1, "unit_price_cents": 100}]},
            {"items": [{"description": "x", "quantity": 1, "unit_price_cents": 1.5}]},
            {"items": [{"description": 3, "quantity": 1, "unit_price_cents": 100}]},
            {"items": [{"description": "x", "quantity": 1, "unit_price_cents": 100, "vat": 9}]},
        ]
        for payload in cases:
            with self.subTest(payload=payload), self.assertRaises(ValueError):
                estimate(payload)


class HttpApiTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = make_server("127.0.0.1", 0)
        cls.base = f"http://127.0.0.1:{cls.server.server_address[1]}"
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def post(self, body: bytes):
        req = urllib.request.Request(
            f"{self.base}/api/estimate", data=body, headers={"Content-Type": "application/json"}, method="POST"
        )
        try:
            with urllib.request.urlopen(req) as resp:
                return resp.status, json.load(resp)
        except urllib.error.HTTPError as e:
            return e.code, json.load(e)

    def test_post_kitchen_with_discount(self):
        status, body = self.post(json.dumps({**KITCHEN, "discount": 10}).encode())
        self.assertEqual(status, 200)
        self.assertEqual(body["formatted"]["total"], "1,783.22 EUR")

    def test_post_invalid_discount_is_400(self):
        status, body = self.post(json.dumps({**KITCHEN, "discount": 150}).encode())
        self.assertEqual(status, 400)
        self.assertIn("between 0 and 100", body["error"])

    def test_post_malformed_json_is_400(self):
        status, body = self.post(b"{not json")
        self.assertEqual(status, 400)
        self.assertIn("error", body)

    def test_index_page_is_served(self):
        with urllib.request.urlopen(f"{self.base}/") as resp:
            self.assertEqual(resp.status, 200)
            self.assertIn("text/html", resp.headers["Content-Type"])
            self.assertIn("/api/estimate", resp.read().decode())

    def test_unknown_path_is_404(self):
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            urllib.request.urlopen(f"{self.base}/nope")
        self.assertEqual(ctx.exception.code, 404)


if __name__ == "__main__":
    unittest.main()

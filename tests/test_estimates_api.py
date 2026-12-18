import json
import threading
import unittest
import urllib.error
import urllib.request

from estimate import store
from estimate.api import make_server


class EstimatesApiTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = make_server("127.0.0.1", 0, store.DEFAULT_DIR)
        cls.base = f"http://127.0.0.1:{cls.server.server_address[1]}"
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def get(self, path):
        try:
            with urllib.request.urlopen(self.base + path) as response:
                return response.status, response.headers["Content-Type"], response.read()
        except urllib.error.HTTPError as e:
            with e:
                return e.code, e.headers["Content-Type"], e.read()

    def test_list(self):
        status, _, body = self.get("/api/estimates")
        self.assertEqual(status, 200)
        self.assertEqual([e["id"] for e in json.loads(body)["estimates"]], ["bathroom", "kitchen", "roof"])

    def test_detail(self):
        status, _, body = self.get("/api/estimates/kitchen")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body)["formatted"]["total"], "1,981.35 EUR")

    def test_unknown_estimate_is_404(self):
        self.assertEqual(self.get("/api/estimates/nope")[0], 404)

    def test_estimates_page_is_served(self):
        status, content_type, body = self.get("/estimates")
        self.assertEqual(status, 200)
        self.assertIn("text/html", content_type)
        self.assertIn(b"<title>Estimates</title>", body)

    def test_stylesheet_is_served(self):
        status, content_type, body = self.get("/style.css")
        self.assertEqual(status, 200)
        self.assertIn("text/css", content_type)
        self.assertIn(b".topbar", body)

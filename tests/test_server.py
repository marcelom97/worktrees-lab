import http.client
import json
import threading
import unittest

from estimate.server import MAX_BODY_BYTES, make_server


class ServerBodyTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = make_server("127.0.0.1", 0)
        cls.port = cls.server.server_address[1]
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def post(self, path, body=b"", headers=None):
        conn = http.client.HTTPConnection("127.0.0.1", self.port)
        try:
            conn.request("POST", path, body=body, headers=headers or {})
            response = conn.getresponse()
            return response.status, json.loads(response.read())
        finally:
            conn.close()

    def test_invalid_content_length_is_400(self):
        status, data = self.post("/api/estimate", headers={"Content-Length": "abc"})
        self.assertEqual(status, 400)
        self.assertEqual(data["error"], "invalid Content-Length")

    def test_body_over_the_limit_is_413(self):
        status, data = self.post("/api/estimate", headers={"Content-Length": str(MAX_BODY_BYTES + 1)})
        self.assertEqual(status, 413)
        self.assertEqual(data["error"], "body too large")

    def test_post_to_a_get_only_path_is_404(self):
        status, _ = self.post("/api/estimates", body=b"{}", headers={"Content-Type": "application/json"})
        self.assertEqual(status, 404)

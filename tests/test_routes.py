import unittest

from estimate import handlers, routes


class MatchTest(unittest.TestCase):
    def test_fixed_path(self):
        handler, params = routes.match("GET", "/api/estimates")
        self.assertIs(handler, handlers.list_estimates)
        self.assertEqual(params, {})

    def test_path_with_a_parameter(self):
        handler, params = routes.match("GET", "/api/estimates/kitchen")
        self.assertIs(handler, handlers.get_estimate)
        self.assertEqual(params, {"id": "kitchen"})

    def test_method_must_match(self):
        self.assertEqual(routes.match("POST", "/api/estimates"), (None, {}))

    def test_unknown_path(self):
        self.assertEqual(routes.match("GET", "/api/estimates/kitchen/extra"), (None, {}))

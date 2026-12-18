"""Every URL the server answers, in one table. To add a page or an API call, add a line here."""

from . import handlers

HTML = "text/html; charset=utf-8"

# (method, path, handler). A path part in braces, like {id}, matches one segment and is passed in request.params.
ROUTES = [
    ("GET", "/", handlers.static_file("index.html", HTML)),
    ("GET", "/estimates", handlers.static_file("estimates.html", HTML)),
    ("GET", "/style.css", handlers.static_file("style.css", "text/css; charset=utf-8")),
    ("GET", "/api/estimates", handlers.list_estimates),
    ("GET", "/api/estimates/{id}", handlers.get_estimate),
    ("POST", "/api/estimate", handlers.calculate_estimate),
]


def match(method: str, path: str):
    """Return (handler, params) for a request, or (None, {}) if no route matches."""
    parts = path.strip("/").split("/")
    for route_method, pattern, handler in ROUTES:
        pattern_parts = pattern.strip("/").split("/")
        if route_method != method or len(pattern_parts) != len(parts):
            continue
        params = {}
        for want, got in zip(pattern_parts, parts, strict=True):
            if want.startswith("{") and want.endswith("}"):
                params[want[1:-1]] = got
            elif want != got:
                break
        else:
            return handler, params
    return None, {}

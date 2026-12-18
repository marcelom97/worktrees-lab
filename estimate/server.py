"""The HTTP server: reads the request, finds its route, sends the response. Standard library only."""

import json
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from . import routes, store
from .handlers import Request, Response, error

MAX_BODY_BYTES = 64 * 1024


class Handler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        self._dispatch("GET", None)

    def do_POST(self) -> None:
        body, problem = self._read_json()
        self._dispatch("POST", body, problem)

    def _dispatch(self, method: str, body: object, problem: Response | None = None) -> None:
        handler, params = routes.match(method, self.path)
        if handler is None:
            self._send(error(HTTPStatus.NOT_FOUND, "not found"))
        elif problem is not None:
            self._send(problem)
        else:
            self._send(handler(Request(params, body, self.server.store_dir)))

    def _read_json(self) -> tuple[object, Response | None]:
        length = self.headers.get("Content-Length", "0")
        if not length.isdigit():
            return None, error(HTTPStatus.BAD_REQUEST, "invalid Content-Length")
        if int(length) > MAX_BODY_BYTES:
            return None, error(HTTPStatus.REQUEST_ENTITY_TOO_LARGE, "body too large")
        try:
            return json.loads(self.rfile.read(int(length)) or b"null"), None
        except json.JSONDecodeError:
            return None, error(HTTPStatus.BAD_REQUEST, "body is not valid JSON")

    def _send(self, response: Response) -> None:
        self.send_response(response.status)
        self.send_header("Content-Type", response.content_type)
        self.send_header("Content-Length", str(len(response.body)))
        self.end_headers()
        self.wfile.write(response.body)


def make_server(host: str = "127.0.0.1", port: int = 8000, store_dir: Path = store.DEFAULT_DIR) -> ThreadingHTTPServer:
    server = ThreadingHTTPServer((host, port), Handler)
    server.store_dir = Path(store_dir)
    return server

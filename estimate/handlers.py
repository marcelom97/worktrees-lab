"""One function per page or API call. Each takes a Request and returns a Response."""

import json
from dataclasses import dataclass, field
from http import HTTPStatus
from pathlib import Path

from . import store
from .calculator import calculate

STATIC = Path(__file__).parent / "static"


@dataclass
class Request:
    params: dict = field(default_factory=dict)  # parts of the path, for example {"id": "kitchen"}
    body: object = None  # the parsed JSON body of a POST, or None
    store_dir: Path = store.DEFAULT_DIR


@dataclass
class Response:
    status: HTTPStatus
    body: bytes
    content_type: str


def json_response(data: object, status: HTTPStatus = HTTPStatus.OK) -> Response:
    return Response(status, json.dumps(data).encode(), "application/json")


def error(status: HTTPStatus, message: str) -> Response:
    return json_response({"error": message}, status)


def static_file(name: str, content_type: str):
    def handler(request: Request) -> Response:
        return Response(HTTPStatus.OK, (STATIC / name).read_bytes(), content_type)

    return handler


def list_estimates(request: Request) -> Response:
    return json_response({"estimates": store.list_all(request.store_dir)})


def get_estimate(request: Request) -> Response:
    try:
        return json_response(store.load(request.store_dir, request.params["id"]))
    except KeyError:
        return error(HTTPStatus.NOT_FOUND, "estimate not found")


def calculate_estimate(request: Request) -> Response:
    try:
        return json_response(calculate(request.body))
    except ValueError as e:
        return error(HTTPStatus.BAD_REQUEST, str(e))

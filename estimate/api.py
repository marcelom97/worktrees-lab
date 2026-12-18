"""Start the web app and its JSON API.

Run it with ``python3 -m estimate.api`` and open http://127.0.0.1:8000/estimates.
"""

import argparse

from . import store
from .calculator import calculate as estimate
from .server import make_server

__all__ = ["estimate", "make_server", "main"]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="estimate.api", description="Serve the estimate API and web pages.")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--data", default=str(store.DEFAULT_DIR), help="folder with saved estimates")
    args = parser.parse_args(argv)
    with make_server(args.host, args.port, args.data) as server:
        print(f"Serving on http://{args.host}:{server.server_address[1]}/", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Saved estimates: one JSON file per estimate in a folder. Standard library only."""

import json
import re
from pathlib import Path

from .pricing import LineItem
from .totals import totals

DEFAULT_DIR = Path(__file__).parent.parent / "data" / "estimates"
ESTIMATE_ID = re.compile(r"[a-z0-9][a-z0-9-]{0,63}")


def _path(folder: Path, estimate_id: str) -> Path:
    if not ESTIMATE_ID.fullmatch(estimate_id):
        raise KeyError(estimate_id)
    return Path(folder) / f"{estimate_id}.json"


def load(folder: Path, estimate_id: str) -> dict:
    """One estimate with its line items and totals. Raises KeyError if it doesn't exist."""
    path = _path(folder, estimate_id)
    if not path.is_file():
        raise KeyError(estimate_id)
    data = json.loads(path.read_text(encoding="utf-8"))
    items = [LineItem(**row) for row in data["items"]]
    discount = data.get("discount", 0)
    return {
        "id": estimate_id,
        "title": data.get("title", estimate_id),
        "customer": data.get("customer", ""),
        "items": [{**row, "net_cents": item.net_cents} for row, item in zip(data["items"], items, strict=True)],
        **totals(items, discount),
    }


def list_all(folder: Path) -> list[dict]:
    """A summary of every saved estimate, sorted by id."""
    summaries = []
    for path in sorted(Path(folder).glob("*.json")):
        if ESTIMATE_ID.fullmatch(path.stem):
            full = load(folder, path.stem)
            summaries.append({key: full[key] for key in ("id", "title", "customer", "total_cents", "formatted")})
    return summaries

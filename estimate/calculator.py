"""The quick calculator: check a request body and return its totals."""

from .pricing import LineItem
from .totals import totals

ITEM_FIELDS = {"description": str, "quantity": int, "unit_price_cents": int}


def _whole_number(value: object) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _parse_item(row: object, index: int) -> LineItem:
    if not isinstance(row, dict) or set(row) != set(ITEM_FIELDS):
        raise ValueError(f"item {index} must have exactly: {', '.join(ITEM_FIELDS)}")
    if not isinstance(row["description"], str):
        raise ValueError(f"item {index}: description must be text")
    for field in ("quantity", "unit_price_cents"):
        if not _whole_number(row[field]) or row[field] < 0:
            raise ValueError(f"item {index}: {field} must be a whole number of 0 or more")
    return LineItem(**row)


def calculate(payload: object) -> dict:
    """Check a request body and return the totals. Raises ValueError on bad input."""
    if not isinstance(payload, dict) or not isinstance(payload.get("items"), list):
        raise ValueError("body must be an object with an 'items' list")
    items = [_parse_item(row, i) for i, row in enumerate(payload["items"])]
    discount = payload.get("discount", 0)
    if not _whole_number(discount):
        raise ValueError("discount must be a whole percentage")
    return totals(items, discount)

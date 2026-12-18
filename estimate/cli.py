import argparse
import json

from .pricing import LineItem
from .render import to_text


def load(path: str) -> tuple[list[LineItem], int]:
    """The line items and the saved discount of an estimate file."""
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    return [LineItem(**row) for row in data["items"]], data.get("discount", 0)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="estimate", description="Print a renovation estimate.")
    parser.add_argument("file", help="JSON file with line items")
    parser.add_argument("--discount", type=int, help="whole percentage discount (0-100); default: the file's discount")
    args = parser.parse_args(argv)

    try:
        items, saved_discount = load(args.file)
        print(to_text(items, saved_discount if args.discount is None else args.discount))
    except ValueError as e:
        parser.error(str(e))
    return 0

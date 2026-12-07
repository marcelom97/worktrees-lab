from .pricing import LineItem, subtotal_cents, total_cents, total_vat_cents


def euros(cents: int) -> str:
    return f"{cents // 100:,}.{cents % 100:02d} EUR"


def to_text(items: list[LineItem]) -> str:
    rows = [
        f"{item.description:<28}{item.quantity:>4} x {euros(item.unit_price_cents):>13}{euros(item.net_cents):>15}"
        for item in items
    ]
    net = subtotal_cents(items)
    rows += [
        "",
        f"{'Subtotal':<47}{euros(net):>13}",
        f"{'VAT':<47}{euros(total_vat_cents(items)):>13}",
        f"{'Total':<47}{euros(total_cents(items)):>13}",
    ]
    return "\n".join(rows)

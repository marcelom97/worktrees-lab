from .pricing import LineItem, discount_cents, subtotal_cents, total_cents, vat_cents


def euros(cents: int) -> str:
    return f"{cents // 100:,}.{cents % 100:02d} EUR"


def to_text(items: list[LineItem], discount: int = 0) -> str:
    rows = [
        f"{item.description:<28}{item.quantity:>4} x {euros(item.unit_price_cents):>13}{euros(item.net_cents):>15}"
        for item in items
    ]
    net = subtotal_cents(items)
    off = discount_cents(net, discount)
    rows += ["", f"{'Subtotal':<47}{euros(net):>13}"]
    if discount > 0:
        rows.append(f"{f'Discount ({discount}%)':<47}{'-' + euros(off):>13}")
    rows += [
        f"{'VAT':<47}{euros(vat_cents(net - off)):>13}",
        f"{'Total':<47}{euros(total_cents(items, discount=discount)):>13}",
    ]
    return "\n".join(rows)

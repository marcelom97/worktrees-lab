"""The totals of an estimate, in cents and as text. Used by the API and the saved estimates."""

from .pricing import LineItem, discount_cents, subtotal_cents, total_cents, vat_cents
from .render import euros


def totals(items: list[LineItem], discount: int = 0) -> dict:
    net = subtotal_cents(items)
    off = discount_cents(net, discount)
    vat = vat_cents(net - off)
    total = total_cents(items, discount=discount)
    return {
        "subtotal_cents": net,
        "discount_percent": discount,
        "discount_cents": off,
        "vat_cents": vat,
        "total_cents": total,
        "formatted": {"subtotal": euros(net), "discount": euros(off), "vat": euros(vat), "total": euros(total)},
    }

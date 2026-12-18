from dataclasses import dataclass

VAT_RATE = 19


@dataclass(frozen=True)
class LineItem:
    description: str
    quantity: int
    unit_price_cents: int

    @property
    def net_cents(self) -> int:
        return self.quantity * self.unit_price_cents


def subtotal_cents(items: list[LineItem]) -> int:
    return sum(item.net_cents for item in items)


def vat_cents(net_cents: int, rate: int = VAT_RATE) -> int:
    return (net_cents * rate + 50) // 100


def discount_cents(net_cents: int, percent: int = 0) -> int:
    if not 0 <= percent <= 100:
        raise ValueError(f"discount must be between 0 and 100, got {percent}")
    return (net_cents * percent + 50) // 100


def total_cents(items: list[LineItem], rate: int = VAT_RATE, discount: int = 0) -> int:
    net = subtotal_cents(items)
    net -= discount_cents(net, discount)
    return net + vat_cents(net, rate)

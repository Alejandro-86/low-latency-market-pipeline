from collections import defaultdict

from .models import MarketEvent


class OrderBookManager:
    """Maintains a simple top-of-book view per symbol."""

    def __init__(self) -> None:
        self._books: dict[str, dict[str, tuple[float, int] | None]] = defaultdict(
            lambda: {"bid": None, "ask": None}
        )

    def apply(self, event: MarketEvent) -> None:
        self._books[event.symbol][event.side] = (event.price, event.size)

    def snapshot(self, symbol: str) -> dict[str, tuple[float, int] | None]:
        return dict(self._books[symbol])

    # TODO: Support full depth, deletes, and out-of-order updates.

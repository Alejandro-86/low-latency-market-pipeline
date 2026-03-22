from datetime import datetime, timezone

from .models import TradingSignal


class SignalEngine:
    """Generates placeholder signals from order book imbalance."""

    def evaluate(
        self, symbol: str, book: dict[str, tuple[float, int] | None]
    ) -> TradingSignal | None:
        bid = book.get("bid")
        ask = book.get("ask")
        if not bid or not ask:
            return None

        bid_size = bid[1]
        ask_size = ask[1]
        total_size = bid_size + ask_size
        if total_size == 0:
            return None

        imbalance = (bid_size - ask_size) / total_size
        if abs(imbalance) < 0.10:
            return None

        signal_type = "buy" if imbalance > 0 else "sell"
        confidence = round(abs(imbalance), 2)
        return TradingSignal(symbol, signal_type, confidence, datetime.now(timezone.utc))

    # TODO: Replace heuristic logic with strategy modules and feature windows.

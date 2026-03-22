from collections.abc import Iterable
from datetime import datetime, timezone

from .models import MarketEvent


class MarketDataIngestor:
    """Placeholder source adapter for exchange feed ingestion."""

    def __init__(self, source_name: str) -> None:
        self.source_name = source_name

    def read_events(self) -> Iterable[MarketEvent]:
        """Yield a small deterministic stream until a real adapter is implemented."""
        sample_events = [
            MarketEvent("AAPL", "bid", 210.10, 50, datetime.now(timezone.utc)),
            MarketEvent("AAPL", "ask", 210.12, 40, datetime.now(timezone.utc)),
            MarketEvent("MSFT", "bid", 425.30, 25, datetime.now(timezone.utc)),
        ]
        yield from sample_events

        # TODO: Replace with websocket or binary-feed ingestion.
        # TODO: Add sequence-gap detection and replay handling.

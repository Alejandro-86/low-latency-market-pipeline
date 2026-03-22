from dataclasses import dataclass
from datetime import datetime


@dataclass(slots=True)
class MarketEvent:
    symbol: str
    side: str
    price: float
    size: int
    timestamp: datetime


@dataclass(slots=True)
class TradingSignal:
    symbol: str
    signal_type: str
    confidence: float
    timestamp: datetime

    # TODO: Add more fields for strategy metadata and execution context.

from .config import PipelineConfig
from .ingestion import MarketDataIngestor
from .order_book import OrderBookManager
from .signals import SignalEngine


class MarketPipeline:
    """Coordinates ingestion, book maintenance, and signal generation."""

    def __init__(self, config: PipelineConfig) -> None:
        self.config = config
        self.ingestor = MarketDataIngestor(config.source_name)
        self.order_book = OrderBookManager()
        self.signal_engine = SignalEngine()

    def run_once(self) -> list[str]:
        outputs: list[str] = []
        for event in self.ingestor.read_events():
            self.order_book.apply(event)
            signal = self.signal_engine.evaluate(
                event.symbol, self.order_book.snapshot(event.symbol)
            )
            if signal is None:
                continue
            outputs.append(
                f"{signal.timestamp.isoformat()} {signal.symbol} {signal.signal_type} confidence={signal.confidence}"
            )
        return outputs

    # TODO: Add async orchestration, metrics, and sink integrations.

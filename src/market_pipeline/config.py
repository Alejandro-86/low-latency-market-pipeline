from dataclasses import dataclass, field


@dataclass(slots=True)
class PipelineConfig:
    """Runtime configuration for the market pipeline."""

    source_name: str = "demo-feed"
    symbols: list[str] = field(default_factory=lambda: ["AAPL", "MSFT"])
    max_depth: int = 10
    signal_window: int = 50
    enable_replay: bool = False

    # TODO: Load configuration from environment variables or a TOML/YAML file.

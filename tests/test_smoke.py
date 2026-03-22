from market_pipeline import MarketPipeline, PipelineConfig


def test_run_once_returns_signal_lines() -> None:
    pipeline = MarketPipeline(PipelineConfig())

    outputs = pipeline.run_once()

    assert isinstance(outputs, list)

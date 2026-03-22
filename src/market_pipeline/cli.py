from .config import PipelineConfig
from .pipeline import MarketPipeline


def main() -> int:
    config = PipelineConfig()
    pipeline = MarketPipeline(config)
    for line in pipeline.run_once():
        print(line)

    # TODO: Add argparse support for source selection and replay mode.
    return 0

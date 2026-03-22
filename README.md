# low-latency-market-pipeline

A low-latency, event-driven market data pipeline that ingests real-time exchange feeds, reconstructs order books, and generates trading signals under realistic data quality constraints.

## Current Status

This repository now contains a lightweight Python skeleton intended to be extended into a real market-data system. The current implementation is intentionally minimal: it simulates a few market events, builds a simple top-of-book snapshot, and emits placeholder signals.

## Project Goals

- Ingest streaming market data from one or more exchanges
- Maintain order book state with sequence-aware updates
- Detect data quality issues such as gaps, late packets, and stale books
- Generate trading signals from normalized market features
- Provide a repeatable environment for backtesting and replay

## Quick Start

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the project in editable mode with development tools:

```bash
python -m pip install -e .[dev]
```

Run the demo pipeline:

```bash
python -m market_pipeline
```

Run tests:

```bash
pytest
```

## Project Structure

```text
.
├── pyproject.toml
├── README.md
├── src/
│   └── market_pipeline/
│       ├── __init__.py
│       ├── __main__.py
│       ├── cli.py
│       ├── config.py
│       ├── ingestion.py
│       ├── models.py
│       ├── order_book.py
│       ├── pipeline.py
│       └── signals.py
└── tests/
	└── test_smoke.py
```

## Module Overview

- `config.py`: runtime configuration object for the pipeline
- `ingestion.py`: placeholder market-data reader
- `models.py`: shared event and signal data models
- `order_book.py`: top-of-book state management
- `signals.py`: placeholder signal generation logic
- `pipeline.py`: orchestration across ingestion, book updates, and signals
- `cli.py`: minimal command-line entrypoint

## TODO

- Replace the sample event generator with a real feed handler
- Add async ingestion and bounded queues for backpressure management
- Implement sequence tracking, gap recovery, and replay support
- Extend the order book from top-of-book to full depth management
- Add strategy abstractions and feature engineering for signals
- Emit metrics, structured logs, and health checks
- Add integration tests with deterministic replay fixtures
- Add benchmark scripts for latency and throughput measurement

## Design Notes

The current scaffold favors a `src/` layout and small modules so the core responsibilities stay separate while the system grows. For an actual low-latency implementation, the next decisions should be around transport choice, event schema stability, backpressure strategy, and the split between Python orchestration and performance-critical components.

# Quant Research Core

This directory is the new deterministic research/execution foundation. The historical ChatGPT micro-cap experiment remains untouched so its results can be reproduced and compared.

## Design rules

1. **Strategies produce signals, never orders.** This prevents research logic from becoming coupled to a broker.
2. **Market data is vendor-neutral.** `MarketDataSource` is the boundary for Yahoo/Polygon/Alpaca/IBKR/crypto feeds.
3. **Execution is broker-neutral.** `Broker` is deliberately small and supports idempotent client order IDs, account reconciliation, open orders and fills.
4. **Costs are first-class.** Every backtest must use an explicit `CostModel`; zero-cost results must be labelled as such.
5. **Risk is outside strategies.** Portfolio constraints must be applied after signals are combined, so a strategy cannot bypass global risk limits.
6. **No look-ahead.** A strategy may only consume observations at or before its `as_of` timestamp.
7. **LLMs are not an execution authority.** Future Deep Research output may become features/signals, but it must pass the same validation, risk and execution layers as any other model.

## Package

- `models.py` — immutable bars, signals, orders and fills.
- `strategy.py` — common signal-generator contract.
- `data.py` — market-data provider contract.
- `broker.py` — future live/paper broker contract.
- `risk.py` — cost model and hard portfolio limits.
- `metrics.py` — deterministic performance metrics.
- `trend.py` — first transparent baseline strategy.

## Next milestone

Build an event-driven backtester that consumes `Strategy` signals, converts them to target positions through a portfolio policy, simulates fills with explicit spread/slippage/commission, and records a complete ledger. Then add CSV/Parquet market-data adapters and an initial cross-sectional Alpha101 subset.

The broker adapter should remain unused by backtests. Paper/live trading will consume the same target orders through a separate execution service.

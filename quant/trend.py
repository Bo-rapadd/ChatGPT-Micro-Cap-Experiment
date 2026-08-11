from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from datetime import timedelta
from typing import Sequence

from .models import BarData, Signal
from .strategy import Strategy


@dataclass(frozen=True)
class TimeSeriesMomentum(Strategy):
    """Simple, deliberately transparent baseline trend signal.

    score is the sign of lookback total return. It is a benchmark for the
    research pipeline, not a claim that this parameterization is optimal.
    """

    lookback: int = 252
    holding_period_days: int = 21
    name: str = "tsmom"

    @property
    def warmup_bars(self) -> int:
        return self.lookback + 1

    def generate(self, history: Sequence[BarData], as_of) -> list[Signal]:
        by_symbol: dict[str, list[BarData]] = defaultdict(list)
        for bar in history:
            if bar.timestamp <= as_of:
                by_symbol[bar.symbol].append(bar)

        signals: list[Signal] = []
        for symbol, bars in by_symbol.items():
            bars.sort(key=lambda item: item.timestamp)
            if len(bars) < self.warmup_bars:
                continue
            window = bars[-self.warmup_bars :]
            raw_return = window[-1].close / window[0].close - 1.0
            score = 1.0 if raw_return > 0 else -1.0 if raw_return < 0 else 0.0
            signals.append(
                Signal(
                    strategy=self.name,
                    symbol=symbol,
                    timestamp=as_of,
                    score=score,
                    horizon=timedelta(days=self.holding_period_days),
                    metadata={"lookback_return": raw_return, "lookback": self.lookback},
                )
            )
        return signals

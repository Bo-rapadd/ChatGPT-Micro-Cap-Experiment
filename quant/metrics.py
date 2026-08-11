from __future__ import annotations

from dataclasses import dataclass
from math import sqrt
from statistics import mean, pstdev
from typing import Sequence


@dataclass(frozen=True)
class PerformanceMetrics:
    total_return: float
    annualized_return: float
    annualized_volatility: float
    sharpe: float
    max_drawdown: float
    observations: int


def compute_metrics(equity: Sequence[float], periods_per_year: int = 252) -> PerformanceMetrics:
    if len(equity) < 2:
        raise ValueError("at least two equity observations are required")
    if any(value <= 0 for value in equity):
        raise ValueError("equity values must be positive")

    returns = [equity[i] / equity[i - 1] - 1.0 for i in range(1, len(equity))]
    total_return = equity[-1] / equity[0] - 1.0
    years = len(returns) / periods_per_year
    annualized_return = (equity[-1] / equity[0]) ** (1.0 / years) - 1.0 if years > 0 else 0.0
    daily_vol = pstdev(returns) if len(returns) > 1 else 0.0
    annualized_volatility = daily_vol * sqrt(periods_per_year)
    sharpe = (mean(returns) / daily_vol * sqrt(periods_per_year)) if daily_vol > 0 else 0.0

    peak = equity[0]
    max_drawdown = 0.0
    for value in equity:
        peak = max(peak, value)
        max_drawdown = min(max_drawdown, value / peak - 1.0)

    return PerformanceMetrics(
        total_return=total_return,
        annualized_return=annualized_return,
        annualized_volatility=annualized_volatility,
        sharpe=sharpe,
        max_drawdown=max_drawdown,
        observations=len(equity),
    )

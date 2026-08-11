from __future__ import annotations

from abc import ABC, abstractmethod
from datetime import datetime
from typing import Sequence

from .models import BarData


class MarketDataSource(ABC):
    """Boundary between research/trading logic and a market-data vendor."""

    @abstractmethod
    def bars(self, symbols: Sequence[str], start: datetime, end: datetime, timeframe: str) -> list[BarData]:
        raise NotImplementedError

    @abstractmethod
    def latest(self, symbols: Sequence[str], timeframe: str) -> list[BarData]:
        raise NotImplementedError

from __future__ import annotations

from abc import ABC, abstractmethod
from datetime import datetime
from typing import Sequence

from .models import BarData, Signal


class Strategy(ABC):
    """Pure signal generator. Strategies never place orders themselves."""

    name: str
    warmup_bars: int = 0

    @abstractmethod
    def generate(self, history: Sequence[BarData], as_of: datetime) -> list[Signal]:
        """Return signals using information available at or before ``as_of`` only."""
        raise NotImplementedError

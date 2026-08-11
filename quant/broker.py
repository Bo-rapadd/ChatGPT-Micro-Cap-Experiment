from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Mapping, Sequence

from .models import Fill, Order


@dataclass(frozen=True)
class BrokerAccount:
    cash: float
    equity: float
    buying_power: float


@dataclass(frozen=True)
class BrokerPosition:
    symbol: str
    quantity: float
    average_price: float
    market_value: float


class Broker(ABC):
    """Execution boundary. Research code must depend on this interface, never a vendor SDK."""

    @abstractmethod
    def account(self) -> BrokerAccount:
        raise NotImplementedError

    @abstractmethod
    def positions(self) -> Sequence[BrokerPosition]:
        raise NotImplementedError

    @abstractmethod
    def submit(self, order: Order) -> str:
        """Submit an idempotent client order and return the broker order id."""
        raise NotImplementedError

    @abstractmethod
    def cancel(self, broker_order_id: str) -> None:
        raise NotImplementedError

    @abstractmethod
    def open_orders(self) -> Mapping[str, Order]:
        raise NotImplementedError

    @abstractmethod
    def fills(self) -> Sequence[Fill]:
        raise NotImplementedError

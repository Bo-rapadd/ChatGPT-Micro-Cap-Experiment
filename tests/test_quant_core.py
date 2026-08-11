from datetime import datetime, timedelta

import pytest

from quant.metrics import compute_metrics
from quant.models import BarData, Order, OrderSide, OrderType, Signal
from quant.risk import RiskLimits, RiskViolation, validate_target_weights


def test_signal_rejects_out_of_range_score():
    with pytest.raises(ValueError):
        Signal("test", "SPY", datetime(2026, 1, 1), 1.01, timedelta(days=1))


def test_limit_order_requires_price():
    with pytest.raises(ValueError):
        Order("abc", "SPY", OrderSide.BUY, 1, OrderType.LIMIT)


def test_bar_rejects_inconsistent_ohlc():
    with pytest.raises(ValueError):
        BarData("SPY", datetime(2026, 1, 1), 100, 99, 98, 100, 1000)


def test_risk_rejects_oversized_position():
    with pytest.raises(RiskViolation):
        validate_target_weights({"SPY": 0.20}, RiskLimits(max_position_weight=0.10))


def test_metrics_drawdown():
    metrics = compute_metrics([100.0, 110.0, 88.0, 99.0])
    assert metrics.max_drawdown == pytest.approx(-0.20)
    assert metrics.total_return == pytest.approx(-0.01)

import numpy as np
import pandas as pd
import pytest

from app.backtest.engine import run_backtest
from app.backtest.strategy import SmaCrossoverStrategy


def _uptrend_prices(n=100):
    dates = pd.date_range("2023-01-01", periods=n, freq="B")
    prices = np.linspace(100, 150, n)  # steady uptrend
    return pd.DataFrame({
        "open": prices, "high": prices * 1.001, "low": prices * 0.999,
        "close": prices, "volume": 1_000_000,
    }, index=dates)


def test_backtest_on_uptrend_beats_starting_cash():
    df = _uptrend_prices()
    strategy = SmaCrossoverStrategy()
    result = run_backtest(df, strategy, starting_cash=10_000, min_history=20)
    assert result.final_equity > 10_000
    assert result.total_return_pct > 0


def test_backtest_equity_curve_never_negative():
    df = _uptrend_prices()
    strategy = SmaCrossoverStrategy()
    result = run_backtest(df, strategy, starting_cash=10_000, min_history=20)
    assert (result.equity_curve >= 0).all()


def test_backtest_raises_with_insufficient_history():
    df = _uptrend_prices(n=10)
    strategy = SmaCrossoverStrategy()
    with pytest.raises(ValueError):
        run_backtest(df, strategy, min_history=20)


def test_backtest_result_is_historical_and_separate_from_paper_state():
    """Sanity check: BacktestResult has no reference to any PaperAccount."""
    df = _uptrend_prices()
    result = run_backtest(df, SmaCrossoverStrategy(), min_history=20)
    assert not hasattr(result, "account")
    assert not hasattr(result, "cash")  # equity_curve/trades only, no live account state

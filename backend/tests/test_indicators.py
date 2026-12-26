import pandas as pd
import numpy as np

from app.indicators.technical import sma, ema, rsi, macd, bollinger_bands, add_all_indicators


def _sample_close():
    # Simple deterministic increasing-then-decreasing series
    return pd.Series([100, 101, 102, 101, 100, 99, 98, 99, 100, 102, 105, 107, 106, 108, 110,
                       109, 111, 113, 112, 115, 117, 116, 118, 120, 119])


def test_sma_matches_manual_calc():
    close = _sample_close()
    result = sma(close, window=5)
    manual = close.rolling(5).mean()
    pd.testing.assert_series_equal(result, manual)


def test_sma_has_nan_before_window():
    close = _sample_close()
    result = sma(close, window=5)
    assert result.iloc[:4].isna().all()
    assert not np.isnan(result.iloc[4])


def test_rsi_bounded_between_0_and_100():
    close = _sample_close()
    result = rsi(close, window=14).dropna()
    assert (result >= 0).all() and (result <= 100).all()


def test_macd_returns_three_series_same_length():
    close = _sample_close()
    macd_line, signal, hist = macd(close)
    assert len(macd_line) == len(signal) == len(hist) == len(close)


def test_bollinger_upper_gte_lower():
    close = _sample_close()
    mid, upper, lower = bollinger_bands(close, window=5)
    valid = mid.notna()
    assert (upper[valid] >= lower[valid]).all()


def test_add_all_indicators_no_lookahead():
    """
    Core anti-leakage test: indicator value at row i must be identical
    whether we compute it over the full series or only over data through
    row i. This proves indicators never use future rows.
    """
    close = _sample_close()
    df_full = pd.DataFrame({
        "open": close, "high": close * 1.01, "low": close * 0.99,
        "close": close, "volume": 1000,
    })
    full_result = add_all_indicators(df_full)

    cutoff = 20
    df_partial = df_full.iloc[: cutoff + 1]
    partial_result = add_all_indicators(df_partial)

    pd.testing.assert_series_equal(
        full_result["sma_20"].iloc[: cutoff + 1], partial_result["sma_20"], check_names=False,
    )
    pd.testing.assert_series_equal(
        full_result["rsi_14"].iloc[: cutoff + 1], partial_result["rsi_14"], check_names=False,
    )

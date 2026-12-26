"""
Feature engineering for the ML model.

Leakage-prevention rules applied here:
1. Every feature at row i is computed only from data at or before row i
   (indicators are rolling/EWM, see indicators.technical).
2. The label at row i looks FORWARD (was there a future up-move?), so the
   label column must be dropped from anything used as a live feature, and
   the last `horizon` rows have no valid label (can't know the future yet)
   and are dropped from training.
3. Train/test splits must be chronological, never random - see model.py.
"""
from __future__ import annotations

import pandas as pd

from app.indicators.technical import add_all_indicators


FEATURE_COLUMNS = [
    "sma_20", "ema_20", "rsi_14", "macd", "macd_signal", "macd_hist",
    "bb_mid", "bb_upper", "bb_lower",
]


def build_feature_frame(price_df: pd.DataFrame, horizon: int = 5,
                         up_threshold: float = 0.0) -> pd.DataFrame:
    """
    price_df: OHLCV DataFrame indexed by timestamp, ascending.
    horizon: how many bars ahead the label looks.
    up_threshold: minimum forward return to count as "up" (default: any
        positive return).

    Returns a DataFrame with feature columns + a binary `label` column
    (1 = price `horizon` bars later is up by more than up_threshold).
    Rows without enough history for indicators, or without a valid future
    label, are dropped.
    """
    df = add_all_indicators(price_df)
    forward_return = df["close"].shift(-horizon) / df["close"] - 1.0
    df["label"] = (forward_return > up_threshold).astype(int)

    # Drop rows where indicators aren't warmed up yet, or label is unknown
    # (last `horizon` rows - we genuinely don't know the future for those).
    df = df.iloc[:-horizon] if horizon > 0 else df
    df = df.dropna(subset=FEATURE_COLUMNS + ["label"])
    return df

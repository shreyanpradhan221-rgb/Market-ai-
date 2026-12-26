"""
Strategy interface for the backtest engine. A Strategy turns point-in-time
data (and optionally a model probability) into a target position
(-1 = short/flat-out, 0 = flat, 1 = long). Kept intentionally simple.
"""
from __future__ import annotations

from abc import ABC, abstractmethod

import pandas as pd


class Strategy(ABC):
    @abstractmethod
    def decide(self, bars_so_far: pd.DataFrame, model_proba_up: float | None) -> int:
        """
        bars_so_far: OHLCV history up to and including "today" - never later.
        model_proba_up: optional ML-estimated probability of an up move,
            or None if not available/not enough history.
        Returns target position: 1 (long), 0 (flat), or -1 (short).
        """
        raise NotImplementedError


class ModelThresholdStrategy(Strategy):
    """Goes long when the model's estimated up-probability exceeds a
    threshold, flat otherwise. Never shorts (kept simple/conservative)."""

    def __init__(self, buy_threshold: float = 0.55):
        self.buy_threshold = buy_threshold

    def decide(self, bars_so_far: pd.DataFrame, model_proba_up: float | None) -> int:
        if model_proba_up is None:
            return 0
        return 1 if model_proba_up >= self.buy_threshold else 0


class SmaCrossoverStrategy(Strategy):
    """Simple, model-free baseline: long when price is above its 20-day
    SMA, flat otherwise. Useful as a sanity-check benchmark for the ML
    strategy above."""

    def decide(self, bars_so_far: pd.DataFrame, model_proba_up: float | None) -> int:
        from app.indicators.technical import sma
        if len(bars_so_far) < 20:
            return 0
        sma_20 = sma(bars_so_far["close"], 20).iloc[-1]
        last_close = bars_so_far["close"].iloc[-1]
        return 1 if last_close > sma_20 else 0

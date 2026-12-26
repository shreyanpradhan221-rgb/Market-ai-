"""
Backtesting engine.

Runs a Strategy bar-by-bar over historical data, using ONLY
`get_bars_as_of`-style point-in-time slices, so the strategy (and any
model it calls) can never see data from beyond the current simulated day.
Produces performance stats that are clearly historical/simulated - these
numbers describe what WOULD have happened, not a promise about the future.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import pandas as pd

from app.backtest.strategy import Strategy
from app.ml.model import PriceMovementEstimator


@dataclass
class BacktestResult:
    equity_curve: pd.Series
    trades: list = field(default_factory=list)
    final_equity: float = 0.0
    total_return_pct: float = 0.0
    max_drawdown_pct: float = 0.0
    num_trades: int = 0
    win_rate_pct: float = 0.0


def run_backtest(price_df: pd.DataFrame, strategy: Strategy,
                  model: PriceMovementEstimator | None = None,
                  starting_cash: float = 10_000.0,
                  min_history: int = 30) -> BacktestResult:
    """
    price_df: FULL historical OHLCV data for the backtest period, ascending
        by timestamp. The engine itself enforces point-in-time access by
        only ever showing the strategy/model `price_df.iloc[:i+1]`.
    """
    cash = starting_cash
    position = 0  # shares held
    position_side = 0  # -1/0/1, mirrors strategy output
    equity_curve = []
    trades = []
    entry_price = None

    for i in range(min_history, len(price_df)):
        bars_so_far = price_df.iloc[: i + 1]  # point-in-time slice only
        today = bars_so_far.iloc[-1]
        price_today = today["close"]

        model_proba = None
        if model is not None:
            model_proba = model.predict_proba_up(bars_so_far)

        target_side = strategy.decide(bars_so_far, model_proba)

        # Execute the position change at today's close (simplifying assumption).
        if target_side != position_side:
            if position_side == 1 and target_side != 1:
                cash += position * price_today
                trades.append({
                    "action": "sell", "price": price_today,
                    "timestamp": bars_so_far.index[-1], "pnl": position * (price_today - entry_price),
                })
                position = 0
            if target_side == 1 and position_side != 1:
                qty = cash / price_today
                position = qty
                cash -= qty * price_today
                entry_price = price_today
                trades.append({"action": "buy", "price": price_today, "timestamp": bars_so_far.index[-1]})
            position_side = target_side

        equity = cash + position * price_today
        equity_curve.append((bars_so_far.index[-1], equity))

    equity_series = pd.Series(
        [e for _, e in equity_curve],
        index=[t for t, _ in equity_curve],
        name="equity",
    )

    if equity_series.empty:
        raise ValueError("Not enough historical data to run a backtest (need more bars than min_history).")

    final_equity = float(equity_series.iloc[-1])
    total_return_pct = (final_equity / starting_cash - 1) * 100

    running_max = equity_series.cummax()
    drawdown = (equity_series - running_max) / running_max
    max_drawdown_pct = float(drawdown.min() * 100)

    sell_trades = [t for t in trades if t["action"] == "sell"]
    wins = [t for t in sell_trades if t["pnl"] > 0]
    win_rate_pct = (len(wins) / len(sell_trades) * 100) if sell_trades else 0.0

    return BacktestResult(
        equity_curve=equity_series, trades=trades, final_equity=final_equity,
        total_return_pct=total_return_pct, max_drawdown_pct=max_drawdown_pct,
        num_trades=len(sell_trades), win_rate_pct=win_rate_pct,
    )

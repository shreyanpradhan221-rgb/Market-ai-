"""
Point-in-time-safe data access layer.

The single most important rule in this whole project is: code that
produces a signal/feature/prediction "as of" some date T must be
*structurally* unable to see data from after T. Rather than trusting every
caller to slice their DataFrames correctly, we enforce it here, in one
place, so a mistake elsewhere can't silently introduce look-ahead bias.
"""
from __future__ import annotations

import datetime as dt

import pandas as pd
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.data.fetcher import fetch_historical_bars
from app.models_db import PriceBar


def store_bars(db: Session, symbol: str, df: pd.DataFrame) -> int:
    """Upsert-ish insert of new bars for `symbol`. Skips bars already stored."""
    existing = {
        ts for (ts,) in db.execute(
            select(PriceBar.timestamp).where(PriceBar.symbol == symbol)
        ).all()
    }
    inserted = 0
    for ts, row in df.iterrows():
        ts_naive = ts.to_pydatetime().replace(tzinfo=None)
        if ts_naive in existing:
            continue
        db.add(PriceBar(
            symbol=symbol, timestamp=ts_naive,
            open=float(row["open"]), high=float(row["high"]),
            low=float(row["low"]), close=float(row["close"]),
            volume=float(row["volume"]),
        ))
        inserted += 1
    db.commit()
    return inserted


def ingest_symbol(db: Session, symbol: str, start: str, end: str) -> int:
    """Fetch historical bars for `symbol` and store any new ones."""
    df = fetch_historical_bars(symbol, start, end)
    return store_bars(db, symbol, df)


def get_bars_as_of(db: Session, symbol: str, as_of: dt.datetime,
                    lookback_days: int | None = None) -> pd.DataFrame:
    """
    THE point-in-time-safe read. Returns only bars with timestamp <= as_of.
    This is the only function that backtest/ML/indicator code should use
    to read price history - never query PriceBar directly elsewhere.
    """
    query = select(PriceBar).where(
        PriceBar.symbol == symbol,
        PriceBar.timestamp <= as_of,
    )
    if lookback_days is not None:
        query = query.where(PriceBar.timestamp >= as_of - dt.timedelta(days=lookback_days))
    query = query.order_by(PriceBar.timestamp.asc())

    rows = db.execute(query).scalars().all()
    if not rows:
        return pd.DataFrame(columns=["open", "high", "low", "close", "volume"])

    data = {
        "timestamp": [r.timestamp for r in rows],
        "open": [r.open for r in rows], "high": [r.high for r in rows],
        "low": [r.low for r in rows], "close": [r.close for r in rows],
        "volume": [r.volume for r in rows],
    }
    df = pd.DataFrame(data).set_index("timestamp")
    return df


def get_full_history(db: Session, symbol: str) -> pd.DataFrame:
    """
    Returns the FULL stored history for a symbol, with no as-of cutoff.
    Use only for display/charting - NEVER for feature/signal generation,
    since it can see the "future" relative to any given bar.
    """
    latest = db.execute(
        select(PriceBar.timestamp).where(PriceBar.symbol == symbol)
        .order_by(PriceBar.timestamp.desc()).limit(1)
    ).scalar()
    if latest is None:
        return pd.DataFrame(columns=["open", "high", "low", "close", "volume"])
    return get_bars_as_of(db, symbol, latest)

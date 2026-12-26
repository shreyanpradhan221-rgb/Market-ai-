"""
Market data fetching.

Primary source:
    Alpha Vantage API

Secondary source:
    Yahoo Finance

Synthetic data:
    Only used when USE_SYNTHETIC_DATA=true
"""

from __future__ import annotations

import datetime as dt
import json
import math
import os
import random
import urllib.parse
import urllib.request

import pandas as pd
from dotenv import load_dotenv

# Load variables from backend/.env
load_dotenv()


class DataFetchError(Exception):
    pass


def _get_alpha_vantage_key() -> str | None:
    """Get Alpha Vantage API key from .env."""
    key = os.getenv("ALPHA_VANTAGE_API_KEY")

    if not key:
        return None

    return key.strip()


def _fetch_alpha_vantage(
    symbol: str,
    start: str,
    end: str,
) -> pd.DataFrame:

    api_key = _get_alpha_vantage_key()

    if not api_key:
        raise DataFetchError(
            "ALPHA_VANTAGE_API_KEY is missing from backend/.env"
        )

    params = urllib.parse.urlencode({
        "function": "TIME_SERIES_DAILY",
        "symbol": symbol,
        "outputsize": "compact",
        "apikey": api_key,
    }) 

    url = f"https://www.alphavantage.co/query?{params}"

    try:
        with urllib.request.urlopen(url, timeout=20) as response:
            data = json.loads(
                response.read().decode("utf-8")
            )

    except Exception as exc:
        raise DataFetchError(
            f"Alpha Vantage connection failed: {exc}"
        ) from exc

    if "Error Message" in data:
        raise DataFetchError(
            f"Alpha Vantage error: {data['Error Message']}"
        )

    if "Note" in data:
        raise DataFetchError(
            f"Alpha Vantage limit: {data['Note']}"
        )

    time_series = data.get("Time Series (Daily)")

    if not time_series:
        raise DataFetchError(
            f"No daily data returned for {symbol}"
        )

    start_date = dt.date.fromisoformat(start)
    end_date = dt.date.fromisoformat(end)

    rows = []

    for date_string, values in time_series.items():

        date = dt.date.fromisoformat(date_string)

        if start_date <= date <= end_date:
            rows.append({
                "timestamp": pd.Timestamp(date),
                "open": float(values["1. open"]),
                "high": float(values["2. high"]),
                "low": float(values["3. low"]),
                "close": float(values["4. close"]),
                "volume": float(values["5. volume"]),
            })

    if not rows:
        raise DataFetchError(
            f"No data found for {symbol} "
            f"between {start} and {end}"
        )

    df = pd.DataFrame(rows)

    df = df.sort_values("timestamp")
    df = df.set_index("timestamp")

    df.index.name = "timestamp"

    return df[
        ["open", "high", "low", "close", "volume"]
    ]


def fetch_historical_bars(
    symbol: str,
    start: str,
    end: str,
    interval: str = "1d",
) -> pd.DataFrame:

    symbol = symbol.upper().strip()

    # ---------------------------------------------
    # 1. Alpha Vantage
    # ---------------------------------------------
    try:

        print(
            f"[Market Data] Requesting real data for {symbol}..."
        )

        df = _fetch_alpha_vantage(
            symbol,
            start,
            end,
        )

        print(
            f"[Market Data] Alpha Vantage returned "
            f"{len(df)} real bars."
        )

        return df

    except DataFetchError as exc:

        print(
            f"[Market Data] Alpha Vantage failed: {exc}"
        )

    # ---------------------------------------------
    # 2. Yahoo Finance fallback
    # ---------------------------------------------
    try:

        import yfinance as yf

        print(
            f"[Market Data] Trying Yahoo Finance..."
        )

        df = yf.download(
            symbol,
            start=start,
            end=end,
            interval=interval,
            progress=False,
            auto_adjust=True,
        )

        if df is not None and not df.empty:

            df = df.rename(columns=str.lower)

            if isinstance(df.columns, pd.MultiIndex):
                df.columns = [
                    c[0].lower()
                    for c in df.columns
                ]

            df.index = (
                pd.to_datetime(
                    df.index,
                    utc=True
                )
                .tz_localize(None)
            )

            print(
                f"[Market Data] Yahoo returned "
                f"{len(df)} bars."
            )

            return df[
                [
                    "open",
                    "high",
                    "low",
                    "close",
                    "volume",
                ]
            ]

    except Exception as exc:

        print(
            f"[Market Data] Yahoo Finance failed: {exc}"
        )

    # ---------------------------------------------
    # 3. Synthetic data
    # ---------------------------------------------
    use_synthetic = (
        os.getenv(
            "USE_SYNTHETIC_DATA",
            "false"
        )
        .strip()
        .lower()
        == "true"
    )

    if use_synthetic:

        print(
            "[Market Data] WARNING: "
            "Using SYNTHETIC data."
        )

        return _generate_synthetic_bars(
            symbol,
            start,
            end,
        )

    raise DataFetchError(
        f"Could not retrieve real market data "
        f"for {symbol}."
    )


def _generate_synthetic_bars(
    symbol: str,
    start: str,
    end: str,
) -> pd.DataFrame:

    rng = random.Random(
        sum(ord(c) for c in symbol)
    )

    start_date = dt.datetime.fromisoformat(start)
    end_date = dt.datetime.fromisoformat(end)

    dates = pd.bdate_range(
        start_date,
        end_date,
    )

    price = 100.0
    rows = []

    for date in dates:

        drift = 0.0002
        shock = rng.gauss(0, 0.015)

        price *= math.exp(
            drift + shock
        )

        high = price * (
            1 + abs(rng.gauss(0, 0.005))
        )

        low = price * (
            1 - abs(rng.gauss(0, 0.005))
        )

        open_price = price * (
            1 + rng.gauss(0, 0.002)
        )

        volume = rng.randint(
            1_000_000,
            5_000_000,
        )

        rows.append([
            open_price,
            high,
            low,
            price,
            volume,
        ])

    df = pd.DataFrame(
        rows,
        columns=[
            "open",
            "high",
            "low",
            "close",
            "volume",
        ],
        index=dates,
    )

    df.index.name = "timestamp"

    return df 
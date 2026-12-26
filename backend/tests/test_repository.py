import datetime as dt

import pandas as pd
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.database import Base
from app.data.repository import store_bars, get_bars_as_of, get_full_history


@pytest.fixture()
def db_session():
    engine = create_engine("sqlite:///:memory:", connect_args={"check_same_thread": False})
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    session = Session()
    yield session
    session.close()


def _sample_df():
    dates = pd.date_range("2024-01-01", periods=10, freq="D")
    return pd.DataFrame({
        "open": range(100, 110), "high": range(101, 111), "low": range(99, 109),
        "close": range(100, 110), "volume": [1000] * 10,
    }, index=dates)


def test_store_and_retrieve_full_history(db_session):
    store_bars(db_session, "TEST", _sample_df())
    result = get_full_history(db_session, "TEST")
    assert len(result) == 10
    assert list(result["close"]) == list(range(100, 110))


def test_store_bars_skips_duplicates(db_session):
    df = _sample_df()
    inserted_first = store_bars(db_session, "TEST", df)
    inserted_second = store_bars(db_session, "TEST", df)
    assert inserted_first == 10
    assert inserted_second == 0


def test_get_bars_as_of_never_returns_future_data(db_session):
    """The critical anti-leakage guarantee: as_of cutoff must be respected."""
    store_bars(db_session, "TEST", _sample_df())
    cutoff = dt.datetime(2024, 1, 5)
    result = get_bars_as_of(db_session, "TEST", cutoff)
    assert (result.index <= cutoff).all()
    assert len(result) == 5  # Jan 1-5 inclusive


def test_get_bars_as_of_empty_for_symbol_before_any_data(db_session):
    store_bars(db_session, "TEST", _sample_df())
    result = get_bars_as_of(db_session, "TEST", dt.datetime(2023, 1, 1))
    assert result.empty

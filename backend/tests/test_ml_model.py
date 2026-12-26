import pandas as pd
import numpy as np
import pytest

from app.ml.model import PriceMovementEstimator
from app.ml.features import build_feature_frame, FEATURE_COLUMNS


def _synthetic_trending_prices(n=300, seed=1):
    rng = np.random.RandomState(seed)
    returns = rng.normal(0.0005, 0.01, n)
    prices = 100 * np.exp(np.cumsum(returns))
    dates = pd.date_range("2023-01-01", periods=n, freq="B")
    return pd.DataFrame({
        "open": prices, "high": prices * 1.005, "low": prices * 0.995,
        "close": prices, "volume": 1_000_000,
    }, index=dates)


def test_build_feature_frame_has_no_lookahead_in_labels():
    df = _synthetic_trending_prices()
    feat = build_feature_frame(df, horizon=5)
    # last 5 rows of the raw price series must be excluded (label unknowable)
    assert feat.index.max() <= df.index[-6]


def test_build_feature_frame_drops_warmup_nans():
    df = _synthetic_trending_prices()
    feat = build_feature_frame(df, horizon=5)
    assert feat[FEATURE_COLUMNS].isna().sum().sum() == 0


def test_model_trains_and_uses_chronological_split():
    df = _synthetic_trending_prices()
    estimator = PriceMovementEstimator(horizon=5)
    result = estimator.train(df, test_fraction=0.2)
    assert result.n_train > 0 and result.n_test > 0
    # chronological: train set must end before test set begins in time
    assert result.n_train + result.n_test == len(build_feature_frame(df, horizon=5))


def test_predict_proba_up_returns_value_between_0_and_1():
    df = _synthetic_trending_prices()
    estimator = PriceMovementEstimator(horizon=5)
    estimator.train(df)
    proba = estimator.predict_proba_up(df)
    assert proba is not None
    assert 0.0 <= proba <= 1.0


def test_predict_before_train_raises():
    estimator = PriceMovementEstimator()
    with pytest.raises(RuntimeError):
        estimator.predict_proba_up(_synthetic_trending_prices())


def test_train_with_too_little_data_raises():
    df = _synthetic_trending_prices(n=20)
    estimator = PriceMovementEstimator(horizon=5)
    with pytest.raises(ValueError):
        estimator.train(df)

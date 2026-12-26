"""
Baseline ML model: estimates the PROBABILITY that price will be up
`horizon` bars from now. This is a statistical estimate, not a guarantee -
every consumer of this module's output must present it as such.

Uses a chronological train/test split (never random / k-fold shuffled) to
avoid leaking future information into training, since financial time
series are autocorrelated and a random split would let the model "see"
data adjacent in time to its test set.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, roc_auc_score

from app.ml.features import FEATURE_COLUMNS, build_feature_frame


@dataclass
class TrainResult:
    model: RandomForestClassifier
    train_accuracy: float
    test_accuracy: float
    test_auc: float | None
    n_train: int
    n_test: int


class PriceMovementEstimator:
    """
    Wraps a scikit-learn classifier. Predictions are always returned as
    probabilities (0.0-1.0), never as a certain up/down call.
    """

    def __init__(self, horizon: int = 5, up_threshold: float = 0.0):
        self.horizon = horizon
        self.up_threshold = up_threshold
        self.model = RandomForestClassifier(
            n_estimators=200, max_depth=5, min_samples_leaf=10,
            random_state=42,
        )
        self._is_fitted = False

    def train(self, price_df: pd.DataFrame, test_fraction: float = 0.2) -> TrainResult:
        feat_df = build_feature_frame(price_df, self.horizon, self.up_threshold)
        if len(feat_df) < 30:
            raise ValueError(
                f"Not enough data to train reliably: only {len(feat_df)} usable rows. "
                "Provide more historical data."
            )

        split_idx = int(len(feat_df) * (1 - test_fraction))
        train_df = feat_df.iloc[:split_idx]
        test_df = feat_df.iloc[split_idx:]

        X_train, y_train = train_df[FEATURE_COLUMNS], train_df["label"]
        X_test, y_test = test_df[FEATURE_COLUMNS], test_df["label"]

        self.model.fit(X_train, y_train)
        self._is_fitted = True

        train_acc = accuracy_score(y_train, self.model.predict(X_train))
        test_acc = accuracy_score(y_test, self.model.predict(X_test))
        test_auc = None
        if y_test.nunique() > 1:
            test_probs = self.model.predict_proba(X_test)[:, 1]
            test_auc = roc_auc_score(y_test, test_probs)

        return TrainResult(
            model=self.model, train_accuracy=train_acc, test_accuracy=test_acc,
            test_auc=test_auc, n_train=len(train_df), n_test=len(test_df),
        )

    def predict_proba_up(self, price_df: pd.DataFrame) -> float | None:
        """
        Returns the estimated PROBABILITY (0.0-1.0) that price will be up
        `horizon` bars from the last available bar in price_df. Returns
        None if there isn't enough history to compute features yet.

        IMPORTANT: this is a statistical estimate from historical patterns,
        not a prediction of certain future price movement.
        """
        if not self._is_fitted:
            raise RuntimeError("Model has not been trained yet - call train() first.")

        from app.indicators.technical import add_all_indicators
        feat_df = add_all_indicators(price_df).dropna(subset=FEATURE_COLUMNS)
        if feat_df.empty:
            return None

        latest = feat_df.iloc[[-1]][FEATURE_COLUMNS]
        proba = self.model.predict_proba(latest)[0, 1]
        return float(proba)

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.data.repository import get_full_history
from app.ml.model import PriceMovementEstimator

router = APIRouter(prefix="/api/model", tags=["model"])


@router.get("/estimate/{symbol}")
def estimate(symbol: str, horizon: int = 5, db: Session = Depends(get_db)):
    """
    Trains a fresh model on all stored history for `symbol` and returns
    a PROBABILITY estimate for an up-move over the next `horizon` bars.
    This is NOT a guarantee of future price movement.
    """
    df = get_full_history(db, symbol.upper())
    if df.empty:
        raise HTTPException(status_code=404, detail=f"No stored data for {symbol.upper()}.")

    estimator = PriceMovementEstimator(horizon=horizon)
    try:
        train_result = estimator.train(df)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    proba_up = estimator.predict_proba_up(df)
    return {
        "symbol": symbol.upper(),
        "horizon_bars": horizon,
        "estimated_probability_up": proba_up,
        "disclaimer": "This is a statistical estimate based on historical patterns, not a guaranteed prediction.",
        "model_diagnostics": {
            "train_accuracy": train_result.train_accuracy,
            "test_accuracy": train_result.test_accuracy,
            "test_auc": train_result.test_auc,
            "n_train_rows": train_result.n_train,
            "n_test_rows": train_result.n_test,
        },
    }
